# 12 Oct 2026

Prompt:
Can we create a summary of the null values in a dataset using PySpark?
I can't find a built in function.

Response:
To systematically audit data quality and identify missing records across your dataset, you can write a distributed PySpark routine that checks every column for null values, calculates the percentage missing, and transposes the result into a clean summary table.

Here is the PySpark and Pandas snippet to generate a complete null-value audit:
[redacted for brevity]

Prompt: 
What about this that I found on Medium. It's neater than yours.

null_df = df_citibike.select([
        count(when(col(c).isNull(), c)).alias(c) for c in df_citibike.columns
        ])

This works great, but I'd like to calculate the resultant percentage for each column.

Response:

That list comprehension is a very clean, idiomatic way to do it in Spark!

To add the percentage for each column, you can fetch the total row count first, and then divide each null count by that total multiplied by 100.

```total_rows = df_citibike.count()

null_pct_df = df_citibike.select([
    (count(when(col(c).isNull(), c)) / total_rows * 100).alias(f"{c}_null_pct") 
    for c in df_citibike.columns
])

null_pct_df.show(truncate=False)```





# 27 Oct 2026

- Prompt: I'm getting this error when I'm running abig operation on my local instance of Spark. It wasn't an issue when running the code on a cluster.

26/10/27 13:23:55 WARN MemoryStore: Not enough space to cache rdd_14_4 in memory! (computed 26.5 MiB so far)
26/10/27 13:23:55 WARN BlockManager: Persisting block rdd_14_4 to disk instead.

- This is a warning, not an error. Spark's caching fallback mechanism (MEMORY_AND_DISK) is working exactly as designed: it tried to store your RDD/DataFrame partitions in RAM, ran out of allocated storage space, and safely spilled them to your local disk instead of crashing.

However, because it's hitting your disk, your iterative queries will run slower due to disk I/O bottlenecks.

Why This Happens in Local Mode
By default, Spark running in local[*] mode allocates a relatively small fraction of memory to the JVM heap for storage. When processing large chunks of your 27-million-row dataset, that default memory pool fills up almost instantly.

How to Fix It
You can easily fix this by explicitly increasing the driver memory allocation in your Spark session builder when running in local mode:

.config("spark.driver.memory", "4g") \  # Increase local RAM allocation (adjust to your machine's RAM)


Prompt:

Please can you give me a Harvard Reference for this:

https://medium.com/@statistics.sudip/preparing-data-for-apache-spark-ml-model-4fedcc31a0f4


Response:

Here is the Harvard reference for the Medium article:Reference List EntryShrestha, S. (2021) Preparing Data for Apache Spark ML Model. Medium, 11 November. Available at: https://medium.com/@statistics.sudip/preparing-data-for-apache-spark-ml-model-4fedcc31a0f4 (Accessed: 27 October 2026).   In-Text Citation Example"...as explored in data preprocessing workflows for distributed environments (Shrestha, 2021)."


Prompt:
I've got an issue.
I created the parquet files along with all my work today, and added a git commit.
The upload failed because the git repo is too big.
I just updated gitignore and commited again.

How can I go back to where I didn't commit the parquet files?

Response:

To fix this, you want to remove the parquet files and the extra commit from your Git history while **keeping your actual files intact** on your hard drive.

Here are the safe steps to roll back that last commit, make sure `.gitignore` is properly respected, and leave your working directory clean:

### Step 1: Soft reset to undo the commit (keeping your files)

Run this command in your terminal. A `--soft` reset undoes the last commit(s) but leaves all your modified and newly added files sitting safely in your working directory:

```bash
git reset --soft HEAD~1

```

*(If you made more than one commit with the large files, change `HEAD~1` to however many commits you need to step back, e.g., `HEAD~2`).*

### Step 2: Verify your `.gitignore` is catching the files

Now that the files are unstaged, check your status to make sure Git is successfully ignoring them:

```bash
git status

```

You should **not** see the `.parquet` files or directories listed under "Untracked files" (or if they were previously tracked, they might show up under changes to be committed). If they are still showing up, double-check that your `.gitignore` file includes the exact folder name or extension (e.g., `*.parquet` or `best_citibike_predictions.parquet/`).

### Step 3: Stage and commit cleanly

Now you can re-stage your code changes and make a clean commit without the large binaries:

```bash
git add .
git commit -m "Complete K-Means clustering and evaluation workflow"

```

### Step 4: Force push (if you already pushed the bad commit)

If you already attempted to push the oversized repo to GitHub/GitLab before realizing it failed, your remote branch has that bad commit history. To overwrite the remote branch with your clean history, run:

```bash
git push origin <your-branch-name> --force

```

## 28th Oct 2026

Prompt:

I have a dataframe that I've exported from spark using a groupby then count. It has an index, then a rideable_type column, and a count column.

I have a pie_chart function that takes a series (like a df['feature'].value_counts() output.

How can I convert it using numpy?

Response:

To convert your DataFrame into the exact Pandas Series format required by your `pie_chart` function (where the categories are the index and the counts are the values) using NumPy, you can extract the columns into NumPy arrays and construct a new Series:

```python
import numpy as np
import pandas as pd

# 1. Extract the columns into NumPy arrays
categories = df["rideable_type"].to_numpy()
counts = df["count"].to_numpy()

# 2. Rebuild as a Pandas Series matching value_counts() structure
series_for_pie = pd.Series(counts, index=categories)

# 3. Pass it to your pie chart function
pie_chart(series_for_pie, palette=graph_palette, title="Rideable Types Distribution")

```

This uses NumPy to cleanly pull the underlying data arrays and maps `rideable_type` back to the index just like a standard `.value_counts()` output.

Prompt:

I am trying to draw a bar graph using my function. 
The graph x axis labels are coming from the index of the data rather the specified column. I can see that I need to add another kwargs parameter to specify which column. Can you help me modify this function?

def vertical_bar_graph(data, palette, x_label, y_label, title, **kwargs):
[redacted for brevity]

Response:

Here is the modified vertical_bar_graph function.

We can add a x_col keyword argument (kwargs.get('x_col', None)). If you pass a specific column name to x_col, it will use that column for the x-axis categories instead of falling back to the Pandas DataFrame index. We also change from data.plot(kind='bar', ...) to standard matplotlib ax.bar(...) when x_col is provided, which gives us explicit control over the x and y data arrays.

[function redacted for brevity]

Prompt:

The graph looks silly because there is 3.5 and a 3.7 value and the labels both say 3! This is the offending piece of code. It would be best if we could detect whether a column is a float or integer and work on that basis. For a float, perhaps assume the user set the precision?

 # Position slightly above the top of the bar
            ax.text(
                p.get_x() + p.get_width() / 2.0, 
                height + (ax.get_ylim()[1] * 0.01), 
                f"{int(height):}", 
                ha='center', 
                va='bottom', 
                color=palette['figure']['text_colour'], 
                fontsize=9,
                fontweight='medium'
            )

Response:

That makes total sense—forcing int(height) truncates any decimal values, turning both 3.5 and 3.7 into a confusing duplicate 3!

To fix this, we can inspect whether the source data column is floating-point or integer-like (or check if the height values have fractional components). If it's a float, we format it with a clean precision (like two decimal places or using the natural float string representation); if it's an integer, we keep the comma-separated integer formatting.

Here is how you can update the label-rendering section inside your vertical_bar_graph function:

[function redacted for brevity]

# 04/11/2026

Prompt:

I have an "hour_of_the_day" feature (0-23).
I'd like to use a sine encoding function before doing kmeans clustering to that 0 hours and 23 hour are 'close' together. Is there a built in function for this? I will also use StandardScaler afterwards.

Response:

There is no single built-in function in PySpark that performs cyclical sine/cosine encoding in a single step, but you can easily implement it using native Spark math functions (sf.sin, sf.cos).
To preserve the cyclical nature of time (so hour 23 is close to hour 0), you must use both sine and cosine transformations together. If you only use sine, hours 0, 12, and 23 will end up with similar values, which confuses the clustering algorithm. Together, they map the 24-hour cycle onto a 2D circle.
Here is the complete, scalable pipeline to encode your hour feature, apply StandardScaler, and prepare your data for KMeans.

import numpy as np
from pyspark.ml.clustering import KMeans
from pyspark.ml.feature import StandardScaler, VectorAssembler
from pyspark.sql import SparkSession
from pyspark.sql import functions as sf

# 1. Generate sample data (0 to 23 hours)
spark = SparkSession.builder.appName("CyclicalEncoding").getOrCreate()
data = [(i,) for i in range(24)]
df = spark.createDataFrame(data, ["hour_of_the_day"])

# 2. Apply Cyclical Sine and Cosine Encoding
# Formula: 2 * pi * hour / max_val
df_encoded = df.withColumn(
    "hour_sin", sf.sin(2 * np.pi * sf.col("hour_of_the_day") / 24)
).withColumn("hour_cos", sf.cos(2 * np.pi * sf.col("hour_of_the_day") / 24))

# 3. Assemble encoded features into a vector for MLlib
assembler = VectorAssembler(
    inputCols=["hour_sin", "hour_cos"], outputCol="cyclical_features"
)
df_vector = assembler.transform(df_encoded)

# 4. Apply StandardScaler
scaler = StandardScaler(
    inputCol="cyclical_features",
    outputCol="scaled_features",
    withStd=True,
    withMean=True,
)
scaler_model = scaler.fit(df_vector)
df_scaled = scaler_model.transform(df_vector)

# 5. Fit KMeans Clustering
kmeans = KMeans(featuresCol="scaled_features", predictionCol="cluster", k=4)
model = kmeans.fit(df_scaled)
result = model.transform(df_scaled)

# View results showing hour 0 and 23 grouping nicely
result.select("hour_of_the_day", "hour_sin", "hour_cos", "cluster").show(
    24, truncate=False
)



17 Nov 2026

Prompt:

I've got this function:

def process_heatmap(df_agg, index_col, columns_col, values_col, title, x_label, y_label, file_name):
    for user_type in ['member', 'casual']:
        # Filter for the specific user type
        subset = df_agg[df_agg['member_casual'] == user_type]
        
        # Pivot the DataFrame to have days of the week as rows and hours as columns
        pivot_df = subset.pivot(
            index=index_col, 
            columns=columns_col, 
            values=values_col
        ).fillna(0)
        
        # Reorder the index to match the day order (Monday to Sunday)
        pivot_df = pivot_df.reindex([d for d in day_mapping.values() if d in pivot_df.index])

        heatmap(
            data=pivot_df,
            palette=graph_palette,
            x_label=x_label,
            y_label=y_label,
            title=f"Activity Heatmap ({user_type.capitalize()} Riders): {title}",
            file_name=f"graphs/{file_name}_{user_type}.png"
        )

I've also got these dataframes:

# Aggregate Day of Week vs Hour of Start
df_heatmap_agg_dow_hour = df_q1.groupBy(
    "day_of_week_start_name",
    "hour_start",
    "member_casual"
).count().toPandas()

# Aggregate Month vs Hour of Start
df_heatmap_agg_month_hour = df_q1.groupBy(
    "month_start_name",
    "hour_start", 
    "member_casual"
).count().toPandas()

# Aggregate Month vs Day of Week
df_heatmap_agg_month_dow = df_q1.groupBy(
    "month_start_name",
    "day_of_week_start_name", 
    "member_casual"
).count().toPandas()

I'd like a dictionary and a loop to efficiently draw these heapmaps.


Response:

You can streamline this significantly by mapping your three aggregated DataFrames to a configuration dictionary, allowing a single clean loop to handle the processing and rendering for all of them.

Here is how you can set up the dictionary and loop:

```python
# 1. Define the configurations for each heatmap analysis
heatmap_configs = {
    "dow_hour": {
        "df": df_heatmap_agg_dow_hour,
        "index_col": "day_of_week_start_name",
        "columns_col": "hour_start",
        "values_col": "count",
        "title": "Day of Week vs Hour",
        "x_label": "Hour of Day",
        "y_label": "Day of Week",
        "file_name": "task2_q1_heatmap_dow_hour"
    },
    "month_hour": {
        "df": df_heatmap_agg_month_hour,
        "index_col": "month_start_name",
        "columns_col": "hour_start",
        "values_col": "count",
        "title": "Month vs Hour",
        "x_label": "Hour of Day",
        "y_label": "Month",
        "file_name": "task2_q1_heatmap_month_hour"
    },
    "month_dow": {
        "df": df_heatmap_agg_month_dow,
        "index_col": "month_start_name",
        "columns_col": "day_of_week_start_name",
        "values_col": "count",
        "title": "Month vs Day of Week",
        "x_label": "Day of Week",
        "y_label": "Month",
        "file_name": "task2_q1_heatmap_month_dow"
    }
}

# 2. Iterate through the dictionary to generate all heatmaps automatically
for config_name, cfg in heatmap_configs.items():
    print(f"Generating heatmaps for: {cfg['title']}...")
    
    process_heatmap(
        df_agg=cfg["df"],
        index_col=cfg["index_col"],
        columns_col=cfg["columns_col"],
        values_col=cfg["values_col"],
        title=cfg["title"],
        x_label=cfg["x_label"],
        y_label=cfg["y_label"],
        file_name=cfg["file_name"]
    )

print("All heatmaps generated successfully!")

```

### Why this approach works well:

* **DRY (Don't Repeat Yourself):** It eliminates repetitive calls to `process_heatmap` by centralizing parameters into a clean dictionary structure.
* **Extensibility:** If you want to add a new heatmap later (e.g., season vs. hour), you just add a single configuration block to the dictionary without touching the execution loop.



18 Nov 2026:

Prompt:

Here is my jupyter notebook. There are many Harvard style references used through the markdown cells. I would like you to collect these together into a single Markdown cell. They should be presented alphabetically by author, and use a bullet point marker for each row (-).

(attached - dat6003-big-data-citibike-pyspark.ipynb)


Response:

Here are the Harvard-style references collected from the markdown cells of your Jupyter notebook, presented alphabetically and formatted as a single Markdown cell using `-` bullet points:

```markdown
### References

- **Accredian Publication (n.d.)** *EDA with PySpark.* Medium. Available at: https://accredianpublication.medium.com/eda-with-pyspark-1f29b7d1618 (Accessed: 12 October 2026).[cite: 21]
- **Domo (2024)** *Data Never Sleeps 12.0.* Available at: https://www.domo.com/learn/infographic/data-never-sleeps-12 (Accessed: 30 October 2026).[cite: 21]
- **GeeksforGeeks (n.d.)** *Python Size of String in Memory.* Available at: https://www.geeksforgeeks.org/python/python-size-of-string-in-memory/ (Accessed: 12 October 2026).[cite: 21]
- **GPS.gov (n.d.)** *GPS Accuracy.* Available at: https://archive.gps.gov/systems/gps/performance/accuracy/ (Accessed: 30 October 2026).[cite: 21]
- **NYC 311 (n.d.)** *Bike Share Program (Citi Bike) Information.* Available at: https://portal.311.nyc.gov/article/?kanumber=KA-02221 (Accessed: 27 October 2026).[cite: 21]
- **Pandas Development Team (n.d.)** *Scaling to large datasets.* Available at: https://pandas.pydata.org/pandas-docs/stable/user_guide/scale.html (Accessed: 12 October 2026).[cite: 21]
- **Relia, K. et al. (2018)** *Socio-spatial Self-organizing Maps: Using Social Media to Assess Relevant Geographies for Exposure to Social Processes*, Proceedings of the ACM on Human-Computer Interaction, 2(CSCW), 145. Available at: https://pmc.ncbi.nlm.nih.gov/articles/PMC6448781/ (Accessed: 16 October 2026).[cite: 21]
- **Walks & Devour (2026)** *NYC by the numbers.* Available at: https://www.walksdevour.com/blog/nyc-by-the-numbers/ (Accessed: 3 November 2026).[cite: 21]
- **Ward, J.S. and Barker, A. (2013)** *Undefined By Data: A Survey of Big Data Definitions.* Available at: https://www.adambarker.org/papers/bigdata_definition.pdf (Accessed: 29 October 2026).[cite: 21]
- **Wikipedia (2026)** *Haversine formula.* Available at: https://en.wikipedia.org/wiki/Haversine_formula (Accessed: 3 November 2026).[cite: 21]



```


19 NOv 2026:

- Prompt:

Please can you create a Harvard reference for "High Performance Spark" by Karua, Polak etc al

Here is a Harvard reference for the 2nd edition co-authored by Holden Karau, Adi Polak, and Rachel Warren (published in 2026 by O'Reilly Media):

Karau, H., Polak, A. and Warren, R. (2026) *High Performance Spark: Best Practices for Scaling and Optimizing Apache Spark*. 2nd edn. O'Reilly Media.

*(If you are referencing the original 2017 first edition by Holden Karau and Rachel Warren instead, let me know and I can adjust the authors, year, and edition details for you.)*



Prompt:

I have to provide a "git log" with my project in a markdown file.
A log table with the following columns would be a good starting point:
Date, Commit Message,Size

Please can you write a python script to produce from a folder that contains  a .git structure?

I need to use this for two projects, so make it generic and reusable please.

Response:

Here is a generic, reusable Python script that inspects a target Git repository and writes a Markdown table containing Date, Commit Message, and Size.

Because "Size" in Git can mean a few different things, the script defaults to net line delta (+added / -deleted and net lines), while also making it easy to switch to diff byte/character size if you prefer.

[script redacted for brevity]

How to Run It Across Your Two Projects
Project 1 (write to a file):

Bash
python git_log_to_md.py /path/to/project_one -o /path/to/project_one/GIT_LOG.md
Project 2 (custom title + patch byte size instead of line counts):

Bash
python git_log_to_md.py /path/to/project_two -t "## Commit History" --size-mode diff_bytes -o /path/to/project_two/COMMIT_LOG.md
Include timestamps instead of just YYYY-MM-DD:

Bash
python git_log_to_md.py /path/to/project_one --date-format "format:%Y-%m-%d %H:%M" -o GIT_LOG.md
Notes on Edge Cases Handled
No external dependencies: Uses only Python's standard library (argparse, pathlib, subprocess, sys) and calls git directly.

Markdown table safety: Pipe characters (|) and line breaks inside commit messages are escaped/flattened so they don't break table columns.

Binary files & initial commits: git show --numstat works cleanly even on the root commit (comparing against an empty tree) and flags binary files (- in Git's numstat) rather than crashing on int().


Prompt:

I'd like to create a PDF from my Jupyter notebook. How should I go about this on a POPOS Linux machine? I have sudo access and can install tooling as required.

Response:

On Pop!_OS (which is Ubuntu-based), the two cleanest ways to convert a `.ipynb` notebook into a PDF are **`nbconvert` with LaTeX (`--to pdf`)**—best for clean math/equations and traditional academic formatting—or **`nbconvert` with WebPDF (`--to webpdf`)**—best for preserving modern HTML/CSS styling and interactive-looking chart layouts without installing a massive TeX distribution.

---

### Option 1: Traditional LaTeX PDF (`jupyter nbconvert --to pdf`)

Best if your notebook relies on LaTeX equations, clean pagination, and classic document styling.

#### 1. Install the required system packages

```bash
sudo apt update
sudo apt install -y texlive-xetex texlive-fonts-recommended texlive-plain-generic pandoc

```

#### 2. Ensure `nbconvert` is installed in your Python/Jupyter environment

```bash
pip install nbconvert

```

*(If you use a virtual environment or Conda/venv for your notebook kernel, run `pip install nbconvert` inside that same environment.)*

#### 3. Convert the notebook to PDF

```bash
jupyter nbconvert --to pdf your_notebook.ipynb

```

* **Hide code cells (great for report-style exports):**
```bash
jupyter nbconvert --to pdf --no-input your_notebook.ipynb

```


* **Specify an output filename:**
```bash
jupyter nbconvert --to pdf your_notebook.ipynb --output report.pdf

```



---

### Option 2: WebPDF via Headless Browser (`--to webpdf`)

Best if you want to avoid multi-gigabyte TeX packages and render closer to how the notebook looks in Jupyter/VS Code.

#### 1. Install `nbconvert` with the `webpdf` extra

```bash
pip install "nbconvert[webpdf]"

```

#### 2. Install Playwright / Chromium dependencies

Depending on your setup, install Playwright's Chromium binary (and system deps if needed):

```bash
playwright install chromium
sudo playwright install-deps chromium

```

#### 3. Convert to PDF

```bash
jupyter nbconvert --to webpdf your_notebook.ipynb

```

*(Add `--allow-chromium-download` on the first run if prompted, or `--no-input` to hide code cells.)*

---

### Quick Troubleshooting Tips on Pop!_OS

* **Missing LaTeX packages during `--to pdf`:** If XeLaTeX complains about a missing `.sty` file (common with certain Unicode symbols or specific packages), installing `texlive-latex-extra` usually resolves it—though it is a larger download.
* **Large or dense outputs:** Very large DataFrame printouts or high-DPI plots can cause awkward page breaks or slow compilation. Truncating wide outputs or setting `figsize` cleanly before exporting helps a lot.
* **Notebook already executed vs. fresh run:** By default, `nbconvert` exports saved cell outputs. If you want it to re-run all cells before generating the PDF, add `--execute` (be mindful of heavy Spark/compute cells taking time).

Which style fits your document better—a formal LaTeX-styled report or a browser-rendered export of your notebook outputs?


# 25 Nov 2026

Prompt:

After the original kmeans clustering exercise, I plotted a few charts where I chose two columns and plotted a scatter of them, colouring them with the cluster number. I'm not sure that this was the most effective way to look at this. Is there a way to extract the features that contributed to the clusters? Then I can plot some of those!

I reran a kmeans after the doing a PCA up to pca_k=4. The result was k=4 for the clusters.
The results are in a dataframe called "best_preditions". It has the original column names, but not the _idx,_vec and _log columns that came from encoding.

df_task3 is the last dataframe after using vectorassembler and before I dropped the columns for the first kmeans:

['rideable_type',
 'member_casual',
 'start_lat',
 'start_lng',
 'end_lat',
 'end_lng',
 'duration_min',
 'length_metres',
 'hour_start',
 'day_of_week_start',
 'month_start',
 'rideable_type_idx',
 'member_casual_idx',
 'rideable_type_vec',
 'member_casual_vec',
 'hour_start_sin',
 'hour_start_cos',
 'day_of_week_start_sin',
 'day_of_week_start_cos',
 'month_start_sin',
 'month_start_cos',
 'length_metres_log',
 'duration_min_log',
 'unscaled_features',
 'features']

This was the code I used to pack in these features into VectorAssembler:

encoded_categorical_cols = [f"{column}_vec" for column in categorical_features]
all_feature_cols = continuous_features + encoded_categorical_cols

print_output("[INFO]",f"All feature columns: {all_feature_cols}", delim='', colour="blue")
assembler = VectorAssembler(
    inputCols=all_feature_cols, outputCol="unscaled_features"
)
df_task3 = assembler.transform(df_task3)

I'd like to:
- Map the PCs back to the original feature names
- Show how much each one contributes to each cluster

Response:

### 1. Map Principal Components Back to Feature Names

Expand `all_feature_cols` using `df_task3` vector sizes so each slot in `pca_model.pc` aligns with its feature/indicator index, then inspect the strongest loadings per PC (using `builtins.abs` to avoid shadowing `pyspark.sql.functions.abs`):

```python
import builtins

expanded_features = []
for col_name in all_feature_cols:
  num_slots = (
      df_task3.schema[col_name].metadata.get("ml_attr", {}).get("num_attrs", 1)
  )
  if num_slots == 1:
    expanded_features.append(col_name)
  else:
    expanded_features.extend(
        f"{col_name}[{i}]" for i in range(int(num_slots))
    )

loadings = pca_model.pc.toArray()
for pc_idx in range(loadings.shape[1]):
  col_vals = loadings[:, pc_idx]
  top_idx = sorted(
      range(len(col_vals)),
      key=lambda i: builtins.abs(col_vals[i]),
      reverse=True,
  )[:4]
  summary = ", ".join(
      f"{expanded_features[i]} ({col_vals[i]:+.3f})" for i in top_idx
  )
  print(f"PC{pc_idx + 1}: {summary}")

```

### 2. Summarize Feature & Metric Contributions by Cluster

Because `best_predictions` (note the spelling vs. `best_preditions`) retains raw/categorical columns after dropping `_idx`, `_vec`, and `_log`, aggregate trip shares and feature means/rates per cluster to see which attributes characterize each group for plotting:

```python
from pyspark.sql import functions as F

total_rows = best_predictions.count()
num_cols = [
    c
    for c in [
        "duration_min",
        "length_metres",
        "hour_start",
        "day_of_week_start",
        "month_start",
        "start_lat",
        "start_lng",
        "end_lat",
        "end_lng",
    ]
    if c in best_predictions.columns
]

exprs = [
    F.count("*").alias("trips"),
    F.round(F.count("*") * 100.0 / F.lit(total_rows), 2).alias("pct_share"),
] + [F.round(F.mean(F.col(c)), 2).alias(f"mean_{c}") for c in num_cols]

for cat_col, val in [("member_casual", "member"), ("rideable_type", "electric_bike")]:
  if cat_col in best_predictions.columns:
    exprs.append(
        F.round(
            F.mean(F.when(F.col(cat_col) == val, 1.0).otherwise(0.0)) * 100.0,
            1,
        ).alias(f"pct_{val}")
    )

cluster_summary = (
    best_predictions.groupBy("prediction").agg(*exprs).orderBy("prediction")
)
cluster_summary.show(truncate=False)

```

Pair the top-loading features on `PC1`–`PC4` with the highest-variance columns in `cluster_summary` when choosing scatter or comparison plots for your report.

