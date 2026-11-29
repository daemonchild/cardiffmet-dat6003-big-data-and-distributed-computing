import re
from pathlib import Path
import lxml.html

INPUT_HTML = "gemini_log.html"
OUTPUT_MD = "ai_usage_log.md"
MAX_CODE_LINES = 5


def redact_code_blocks(text: str, max_lines: int = MAX_CODE_LINES) -> str:
    """Keep the first `max_lines` of any fenced code block and append (etc, redacted...)."""
    pattern = re.compile(r"```([a-zA-Z0-9_+-]*)\n(.*?)```", re.DOTALL)

    def _replacer(match: re.Match) -> str:
        lang = match.group(1)
        code = match.group(2).rstrip("\n")
        lines = code.splitlines()
        if len(lines) <= max_lines:
            return f"```{lang}\n{code}\n```"
        kept = "\n".join(lines[:max_lines])
        return f"```{lang}\n{kept}\n(etc, redacted...)\n```"

    return pattern.sub(_replacer, text)


def html_node_to_markdown(node) -> str:
    """Convert a Gemini message DOM node into clean Markdown."""
    # Convert code blocks (<code-block> or <pre><code>) into fenced blocks first
    for code_block in node.xpath(".//code-block | .//pre"):
        lang_nodes = code_block.xpath(".//*[contains(@class, 'code-block-decoration')]//span")
        lang = lang_nodes[0].text_content().strip().lower() if lang_nodes else ""
        if lang in ("code snippet", ""):
            lang = ""
        code_nodes = code_block.xpath(".//code")
        raw_code = code_nodes[0].text_content() if code_nodes else code_block.text_content()
        raw_code = raw_code.strip("\n")
        fenced = f"\n```{lang}\n{raw_code}\n```\n"
        parent = code_block.getparent()
        if parent is not None:
            replacement = lxml.html.Element("div")
            replacement.text = fenced
            parent.replace(code_block, replacement)

    # Convert inline code
    for inline_code in node.xpath(".//code"):
        txt = inline_code.text_content()
        inline_code.text = f"`{txt}`"

    # Extract paragraphs, list items, and fenced blocks in document order
    blocks = []
    for elem in node.xpath(".//p | .//li | .//h1 | .//h2 | .//h3 | .//h4 | .//div[starts-with(text(), '\n```')]"):
        text = elem.text_content().strip()
        if not text:
            continue
        if elem.tag == "li":
            blocks.append(f"- {text}")
        elif elem.tag in ("h1", "h2", "h3", "h4"):
            blocks.append(f"**{text}**")
        else:
            blocks.append(text)

    if not blocks:
        blocks = [node.text_content().strip()]

    return "\n\n".join(blocks)


def format_blockquote(md_text: str) -> str:
    """Prefix every line of the response with '> ' to match the example log."""
    lines = md_text.splitlines()
    return "\n".join(f"> {line}" if line.strip() else ">" for line in lines)


def parse_gemini_html(html_path: str, output_path: str) -> None:
    raw_html = Path(html_path).read_text(encoding="utf-8")
    doc = lxml.html.fromstring(raw_html)

    turns = doc.xpath('//*[contains(@class, "conversation-container")]')
    out_lines = [
        '# <span style="color:#4DA6FF">AI Usage Log — CitiBike Project</span>',
        "",
        "---",
        "",
        '## <span style="color:#2EC4B6">[Date — update from Takeout/session metadata]</span>',
        "",
    ]

    for idx, turn in enumerate(turns, start=1):
        uq_nodes = turn.xpath('.//user-query//*[contains(@class, "query-text")]')
        mr_nodes = turn.xpath('.//model-response//*[contains(@class, "markdown-main-panel")]')

        if not uq_nodes and not mr_nodes:
            continue

        prompt_md = html_node_to_markdown(uq_nodes[0]) if uq_nodes else ""
        response_md = html_node_to_markdown(mr_nodes[0]) if mr_nodes else ""

        prompt_md = redact_code_blocks(prompt_md)
        response_md = redact_code_blocks(response_md)

        out_lines.append('### <span style="color:#ED6A24">Prompt</span>')
        out_lines.append(prompt_md)
        out_lines.append("")
        out_lines.append('### <span style="color:#FFB703">Response</span>')
        out_lines.append(format_blockquote(response_md))
        out_lines.append("")
        out_lines.append("---")
        out_lines.append("")

    Path(output_path).write_text("\n".join(out_lines), encoding="utf-8")
    print(f"Wrote {len(turns)} turns to {output_path}")


if __name__ == "__main__":
    parse_gemini_html(INPUT_HTML, OUTPUT_MD)