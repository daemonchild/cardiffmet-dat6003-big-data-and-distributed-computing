#!/usr/bin/env python3
"""
Generate a Markdown Git log table (Date, Commit Message, Size) from a Git repository.

Usage:
    python git_log_to_md.py /path/to/repo -o GIT_LOG.md
    python git_log_to_md.py /path/to/repo --size-mode diff_bytes --branch main

Created by Google Gemini, 19/11/2024
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


def run_git(repo_path: Path, args: list[str]) -> str:
    """Run a Git command in `repo_path` and return stdout."""
    result = subprocess.run(
        ["git", "-C", str(repo_path), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if result.returncode != 0:
        raise RuntimeError(
            f"Git command failed ({' '.join(args)}):\n{result.stderr.strip()}"
        )
    return result.stdout


def validate_repo(repo_path: Path) -> None:
    """Ensure `repo_path` exists and is inside a valid Git work tree."""
    if not repo_path.exists() or not repo_path.is_dir():
        raise FileNotFoundError(f"Directory does not exist: {repo_path}")

    inside = run_git(repo_path, ["rev-parse", "--is-inside-work-tree"]).strip()
    if inside != "true":
        raise ValueError(f"Not a Git repository: {repo_path}")


def escape_md(text: str) -> str:
    """Escape pipe characters and normalize newlines for Markdown table cells."""
    cleaned = " ".join(text.splitlines()).strip()
    return cleaned.replace("|", r"\|")


def format_bytes(num_bytes: int) -> str:
    """Format byte counts cleanly."""
    if num_bytes < 1024:
        return f"{num_bytes} B"
    for unit in ("KB", "MB", "GB"):
        num_bytes_f = num_bytes / 1024.0
        if num_bytes_f < 1024.0 or unit == "GB":
            return f"{num_bytes_f:.1f} {unit}"
        num_bytes = int(num_bytes_f)
    return f"{num_bytes} B"


def get_commit_hashes(repo_path: Path, rev_range: str | None, max_count: int | None) -> list[str]:
    """Retrieve commit SHAs in reverse chronological order."""
    args = ["log", "--format=%H"]
    if max_count is not None:
        args.append(f"-n{max_count}")
    if rev_range:
        args.append(rev_range)
    output = run_git(repo_path, args).strip()
    return output.splitlines() if output else []


def get_commit_metadata(repo_path: Path, commit_hash: str, date_format: str) -> tuple[str, str]:
    """Return (formatted_date, subject) for a commit."""
    raw = run_git(
        repo_path,
        ["show", "-s", f"--format=%ad%x00%s", f"--date={date_format}", commit_hash],
    )
    parts = raw.rstrip("\r\n").split("\x00", maxsplit=1)
    date_str = parts[0] if len(parts) > 0 else ""
    subject = parts[1] if len(parts) > 1 else ""
    return date_str, subject


def get_commit_size(repo_path: Path, commit_hash: str, size_mode: str) -> str:
    """
    Calculate commit size using one of:
      - 'lines': net changed lines + (+added/-deleted)
      - 'diff_bytes': UTF-8 byte length of the commit patch
    """
    if size_mode == "diff_bytes":
        patch = run_git(repo_path, ["show", "--patch", "--format=", commit_hash])
        byte_len = len(patch.encode("utf-8"))
        return f"{format_bytes(byte_len)} ({byte_len:,} B)"

    # Default: 'lines' via --numstat
    numstat = run_git(repo_path, ["show", "--numstat", "--format=", commit_hash])
    added = 0
    deleted = 0
    binary_files = 0

    for line in numstat.splitlines():
        if not line.strip():
            continue
        cols = line.split("\t", maxsplit=2)
        if len(cols) < 2:
            continue
        ins_str, del_str = cols[0].strip(), cols[1].strip()
        if ins_str == "-" or del_str == "-":
            # Binary files report '-' in numstat
            binary_files += 1
            continue
        added += int(ins_str)
        deleted += int(del_str)

    net = added - deleted
    net_formatted = f"{net:+d}" if net != 0 else "0"
    summary = f"{net_formatted} lines (+{added}/-{deleted})"
    if binary_files:
        summary += f", {binary_files} bin"
    return summary


def build_markdown_table(
    repo_path: Path,
    rev_range: str | None = None,
    date_format: str = "short",
    size_mode: str = "lines",
    max_count: int | None = None,
    title: str | None = None,
) -> str:
    """Build the complete Markdown document string."""
    hashes = get_commit_hashes(repo_path, rev_range=rev_range, max_count=max_count)

    heading = title or f"# Git Log — {escape_md(repo_path.resolve().name)}"
    lines: list[str] = [
        heading,
        "",
        "| Date | Commit Message | Size |",
        "| :--- | :--- | ---: |",
    ]

    for commit_hash in hashes:
        date_str, subject = get_commit_metadata(repo_path, commit_hash, date_format=date_format)
        size_str = get_commit_size(repo_path, commit_hash, size_mode=size_mode)

        row = (
            f"| {escape_md(date_str)} "
            f"| {escape_md(subject)} "
            f"| {escape_md(size_str)} |"
        )
        lines.append(row)

    if not hashes:
        lines.append("| — | *No commits found* | — |")

    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a Markdown table of Git commits (Date, Commit Message, Size)."
    )
    parser.add_argument(
        "repo_path",
        type=Path,
        help="Path to the folder containing (or inside) a .git repository.",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Output Markdown file path. If omitted, prints to stdout.",
    )
    parser.add_argument(
        "-t",
        "--title",
        type=str,
        default=None,
        help="Custom Markdown heading (defaults to '# Git Log — <folder_name>').",
    )
    parser.add_argument(
        "-r",
        "--rev-range",
        type=str,
        default=None,
        help="Optional Git revision/branch/range (e.g., 'main', 'v1.0..HEAD', 'HEAD~20..HEAD').",
    )
    parser.add_argument(
        "-n",
        "--max-count",
        type=int,
        default=None,
        help="Limit the number of most recent commits included.",
    )
    parser.add_argument(
        "--date-format",
        type=str,
        default="short",
        help="Git --date format (e.g., 'short' for YYYY-MM-DD, 'iso', 'relative', or 'format:%%Y-%%m-%%d %%H:%%M').",
    )
    parser.add_argument(
        "--size-mode",
        choices=["lines", "diff_bytes"],
        default="lines",
        help="How 'Size' is calculated: 'lines' (default: net & +/- lines) or 'diff_bytes' (patch size in bytes).",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        validate_repo(args.repo_path)
        markdown = build_markdown_table(
            repo_path=args.repo_path,
            rev_range=args.rev_range,
            date_format=args.date_format,
            size_mode=args.size_mode,
            max_count=args.max_count,
            title=args.title,
        )
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(markdown, encoding="utf-8")
        print(f"Wrote Git log table to {args.output}")
    else:
        sys.stdout.write(markdown)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())