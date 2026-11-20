from pathlib import Path

html_path = Path("dat6003-big-data-citibike-pyspark.html")
link_tag = """<link rel="stylesheet" href="darkmode_notebook.css">"""

html = html_path.read_text(encoding="utf-8")
if link_tag not in html:
    html = html.replace("</head>", link_tag + "\n</head>", 1)
    html_path.write_text(html, encoding="utf-8")