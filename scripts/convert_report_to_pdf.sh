#!/usr/bin/env bash

# This script converts a markdown file to a PDF with a specified CSS style.
if [[ $# -ne 2 ]]; then
    echo "Error: Two parameters are required." >&2
    echo "Usage: $0 [screen|paper] [screen|paper]" >&2
    exit 1
fi

CSS_FILE="../style-sheets/report-css-${2}.css"
SRC_MD=$1
STYLED_MD="styled-${1}"
OUT_PDF="${1%.md}.pdf"

# Build the report with the specified CSS and convert to PDF
{ echo "<style>"; cat "$CSS_FILE"; echo "</style>"; cat "$SRC_MD"; } > "$STYLED_MD"
pandoc "$STYLED_MD" -f markdown-yaml_metadata_block --pdf-engine=weasyprint -o "$OUT_PDF"
rm -f "$STYLED_MD"