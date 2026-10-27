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

