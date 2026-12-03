import json

# Load notebook file
notebook_path = "assessment/notebooks/dat6003-big-data-citibike-pyspark-writ1.ipynb" 

with open(notebook_path, "r", encoding="utf-8") as f:
    nb = json.load(f)

print("This goes in the index cell:\n\n")
for cell in nb["cells"]:
    if cell["cell_type"] == "markdown":
        for line in cell["source"]:
            line_stripped = line.strip()
            if line_stripped.startswith("# "):
                title = line_stripped.replace("# ", "")
                anchor = title.lower().replace(" ", "-").replace(".", "").replace(":", "")
                print(f'<a href="#{anchor}"><b>{title}</b></a><br>')
            elif line_stripped.startswith("## "):
                title = line_stripped.replace("## ", "")
                print(f'&nbsp;&nbsp;&nbsp;&nbsp;{title}<br>')
            elif line_stripped.startswith("### "):
                title = line_stripped.replace("### ", "")
                print(f'&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>{title}</i><br>')
            elif line_stripped.startswith("#### "):
                title = line_stripped.replace("#### ", "")
                print(f'&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- {title}<br>')