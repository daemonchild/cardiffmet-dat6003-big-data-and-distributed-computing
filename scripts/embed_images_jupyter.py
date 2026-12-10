import base64
import json
import mimetypes
import os
import re
import sys


# Matches Markdown images: ![alt text](path "optional title")
MD_IMAGE_RE = re.compile(r'!\[([^\]]*)\]\(([^)\s]+)(?:\s+"[^"]*")?\)')

# Matches HTML <img> tags: <img ... src="path" ...>
HTML_IMG_RE = re.compile(r'(<img\b[^>]*?\bsrc=["\'])([^"\']+)(["\'][^>]*>)')


def encode_image_as_data_uri(image_path: str) -> str:
  """Reads a local image file and returns a base64 data URI string."""
  mime_type, _ = mimetypes.guess_type(image_path)
  if not mime_type:
    mime_type = "application/octet-stream"

  with open(image_path, "rb") as img_file:
    encoded_bytes = base64.b64encode(img_file.read())

  encoded_str = encoded_bytes.decode("ascii")
  return f"data:{mime_type};base64,{encoded_str}"


def resolve_local_image(target: str, base_dir: str) -> str | None:
  """Resolves a target path to an existing local file, or returns None if skipped."""
  # Skip already-inline data URIs, web URLs, and query/fragment-only links
  lowered = target.strip().lower()
  if lowered.startswith(("data:", "http://", "https://", "#")):
    return None

  # Strip optional query string or anchor if present
  clean_target = target.split("?", 1)[0].split("#", 1)[0]
  if not clean_target:
    return None

  candidate_path = os.path.normpath(os.path.join(base_dir, clean_target))
  if os.path.isfile(candidate_path):
    return candidate_path

  return None


def embed_images_in_notebook(input_ipynb: str, output_ipynb: str) -> None:
  """Replaces local image links in markdown cells with inline base64 images."""
  with open(input_ipynb, "r", encoding="utf-8") as f:
    notebook = json.load(f)

  notebook_dir = os.path.dirname(os.path.abspath(input_ipynb))
  cells = notebook.get("cells", [])

  replaced_count = 0
  missing_paths = []

  for cell in cells:
    if cell.get("cell_type") != "markdown":
      continue

    source = cell.get("source", [])
    # Jupyter stores cell source either as a list of lines or a single string
    if isinstance(source, list):
      text = "".join(source)
      was_list = True
    else:
      text = str(source)
      was_list = False

    def replace_md_match(match: re.Match) -> str:
      nonlocal replaced_count
      alt_text = match.group(1)
      raw_path = match.group(2)
      resolved = resolve_local_image(raw_path, notebook_dir)
      if resolved is None:
        if not raw_path.strip().lower().startswith(("data:", "http://", "https://")):
          missing_paths.append(raw_path)
        return match.group(0)

      data_uri = encode_image_as_data_uri(resolved)
      replaced_count += 1
      return f"![{alt_text}]({data_uri})"

    def replace_html_match(match: re.Match) -> str:
      nonlocal replaced_count
      prefix = match.group(1)
      raw_path = match.group(2)
      suffix = match.group(3)
      resolved = resolve_local_image(raw_path, notebook_dir)
      if resolved is None:
        if not raw_path.strip().lower().startswith(("data:", "http://", "https://")):
          missing_paths.append(raw_path)
        return match.group(0)

      data_uri = encode_image_as_data_uri(resolved)
      replaced_count += 1
      return f"{prefix}{data_uri}{suffix}"

    updated_text = MD_IMAGE_RE.sub(replace_md_match, text)
    updated_text = HTML_IMG_RE.sub(replace_html_match, updated_text)

    if updated_text != text:
      if was_list:
        cell["source"] = updated_text.splitlines(keepends=True)
      else:
        cell["source"] = updated_text

  with open(output_ipynb, "w", encoding="utf-8") as f:
    json.dump(notebook, f, indent=1, ensure_ascii=False)
    f.write("\n")

  print(f"Saved '{output_ipynb}' with {replaced_count} embedded image(s).")
  if missing_paths:
    unique_missing = sorted(set(missing_paths))
    print("Skipped/unfound local paths:")
    for path in unique_missing:
      print(f"  - {path}")


if __name__ == "__main__":
  if len(sys.argv) != 3:
    print("Usage: python embed_notebook_images.py <input.ipynb> <output.ipynb>")
    sys.exit(1)

  embed_images_in_notebook(sys.argv[1], sys.argv[2])