import argparse
import json
from pathlib import Path


def extract_markdown_cells(input_path: Path, output_path: Path) -> int:
    with input_path.open("r", encoding="utf-8") as f:
        notebook = json.load(f)

    cells = notebook.get("cells", [])
    markdown_blocks: list[str] = []

    for cell in cells:
        if cell.get("cell_type") == "markdown":
            source = cell.get("source", [])
            # `source` can be a list of lines or a single string
            content = "".join(source) if isinstance(source, list) else str(source)
            markdown_blocks.append(content.rstrip("\n"))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as f:
        f.write("\n\n".join(markdown_blocks))
        if markdown_blocks:
            f.write("\n")

    return len(markdown_blocks)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Extract markdown cells from a Jupyter notebook into an output file."
    )
    parser.add_argument(
        "-i",
        "--input",
        required=True,
        type=Path,
        help="Path to the input Jupyter notebook (.ipynb)",
    )
    parser.add_argument(
        "-o",
        "--output",
        required=True,
        type=Path,
        help="Path to the output file",
    )

    args = parser.parse_args()
    count = extract_markdown_cells(args.input, args.output)
    print(f"Extracted {count} markdown cell(s) to '{args.output}'.")


if __name__ == "__main__":
    main()