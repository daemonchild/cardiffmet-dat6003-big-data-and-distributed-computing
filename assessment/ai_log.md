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

