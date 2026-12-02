<font color=#003B70 size=50>Big Data and Distributed Computing</font><br>
<font size=50>Citi Bike New York Data Project</font><br>
<font size=20 color=#ED6A24>Assessment Notebook  - Writ1</font><br>


|**Assessment Code:** |WRIT1|
|---|---|
|**Author:**|Tom Rowan, ST20285213|
|**Course:**|DAT6003_S1_26|
|**Course Tutor:**|Imtiaz Hussain Khan, PhD|

---
# Project Overview

> The aim of this assessment is to critically evaluate and implement distributed computing paradigms, applying advanced techniques to perform exploratory data analysis (EDA), clustering, and prediction modelling on the NYC Citi Bike Trip History dataset. 

> You will explore challenges and trade-offs in distributed systems, including scalability, partitioning, shuffle operations, performance optimisation, data quality, privacy and governance. You are expected to incorporate relevant academic literature and critically reflect on the choice of tools, techniques and design decisions.

> The dataset comprises Citi Bike trip records from March to August 2026, capturing large-scale urban mobility patterns across New York City. Key attributes include rideable type, start and end timestamps, start/end stations, geographic coordinates, and member/casual user type. 

> The data is freely available from the official Citi Bike trip-data repository: https://s3.amazonaws.com/tripdata/index.html

---
# Contents

<a href="#project-overview"><b>Project Overview</b></a><br>
<a href="#contents"><b>Contents</b></a><br>
&nbsp;&nbsp;&nbsp;&nbsp;Repository Folder Structure<br>
<a href="#running-this-jupyter-notebook"><b>Running this Jupyter Notebook</b></a><br>
&nbsp;&nbsp;&nbsp;&nbsp;Local Spark Instance<br>
&nbsp;&nbsp;&nbsp;&nbsp;Simulated Spark Cluster and Jupyter Notebook Server<br>
&nbsp;&nbsp;&nbsp;&nbsp;Physical Spark Cluster and Jupyter Notebook Server<br>
&nbsp;&nbsp;&nbsp;&nbsp;Set Cluster Parameters<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Cluster Mode</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Worker Memory</i><br>
<a href="#initialise-notebook"><b>Initialise Notebook</b></a><br>
&nbsp;&nbsp;&nbsp;&nbsp;External Imports<br>
&nbsp;&nbsp;&nbsp;&nbsp;Internal Imports<br>
&nbsp;&nbsp;&nbsp;&nbsp;Graph Palettes<br>
<a href="#task-1-data-comprehension-and-preparation"><b>Task 1: Data Comprehension and Preparation</b></a><br>
&nbsp;&nbsp;&nbsp;&nbsp;Task 1a: Download and Ingest into Spark<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Download of Source Datasets</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Check for Internet connectivity</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Perform the download</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Connect to the Spark Cluster</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Import the Dataset from CSV</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Initial Exploration of the Dataset</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;Task 1b: Evaluation of the Dataset as "Big Data"<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Volume</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Velocity</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Variety</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Veracity</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Value</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;Task 1c: Preprocessing<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Drop Duplicates</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Filter Null Values</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Feature Engineering of Temporal Features</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Filter Out-of-bounds Trips</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Validate that data is within date boundaries</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Filter Invalid Trip Durations</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Feature Engineering of Geospatial Features</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Remove Columns</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Summarise the final validated dataset</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;Task 1d: Data-Preparation Decisions and Implications<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Dropping Duplicate Rows</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Filtering Null Values</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Engineered Temporal Features</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Validation of Geographic Coordinates</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Validate Data is within Date Boundaries</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Filtering Invalid Trip Durations</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Feature Engineering of Geospatial Features</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Removed Unwanted Columns</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Implications for Spark</i><br>
<a href="#task-2-exploratory-data-analysis-(eda)-and-performance-optimisation"><b>Task 2: Exploratory Data Analysis (EDA) and Performance Optimisation</b></a><br>
&nbsp;&nbsp;&nbsp;&nbsp;Task 2a: Proposed Questions<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Q1. Demand Patterns and User Segmentation (Dynamic Pricing and Discounts)</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Q2. Vehicle Dynamics: Electric vs. Classic Bikes</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Q3. Hotspots Through Time and Space</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Q4. Duration Anomalies and Asset Vulnerability Risk</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Q5. Commuter Routines vs. Recreational Exploration</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;Tasks 2b-e:<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Q1. Demand Patterns and User Segmentation (Dynamic Pricing and Discounts)</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Analysis (Including Tasks C and E)<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Q2: Vehicle Dynamics: Electric vs. Classic Bikes</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Analysis (Including Tasks C and E)<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Q3. Hotspots Through Time and Space</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Analysis (Including Tasks C and E)<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Q4. Duration Anomalies and Asset Vulnerability Risk</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Distribution of Trip Duration<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Exploring Additional Revenue for Late Returns<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Focusing on Lost Bike Hot Spots<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Analysis (including Tasks C and E)<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Q5. Commuter Routines vs. Recreational Exploration</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Distribution of Trip Length<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Round Trips<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Bounding Boxes<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Round Trip by Percentile<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Plotting HotSpots for Round Trips on a Map<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Analysis (including Tasks C and E)<br>
<a href="#task-3-distributed-clustering"><b>Task 3: Distributed Clustering</b></a><br>
&nbsp;&nbsp;&nbsp;&nbsp;Task 3a - VectorAssembler<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Feature Selection</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Perform Encoding for All Features</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;Task 3b<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Run KMeans</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;Task 3d - Silhouette Score and Elbow Method Analysis<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Elbow Method</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;Task 3c - Analysis Across Different Dimensions<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Plotting the Clusters</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Geographic Plot<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Duration vs Length<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Duration vs Hour of Start<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>PCA - Principal Component Analysis</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Replotting the Silhouette and Elbow Charts post PCA<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Plotting PCA1 and PCA2<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Mapping PCs to Original Features<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>PCA and Cluster Analysis</i><br>
&nbsp;&nbsp;&nbsp;&nbsp;Task 3e - Critical Assessment<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Strengths, Limitations and Computational Trade-offs</i><br>
<a href="#reproducibility-and-genai-requirements"><b>Reproducibility and GenAI Requirements</b></a><br>
&nbsp;&nbsp;&nbsp;&nbsp;Gen AI Usage<br>
&nbsp;&nbsp;&nbsp;&nbsp;Design Decisions<br>
&nbsp;&nbsp;&nbsp;&nbsp;Evidence Logs<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Gource Visualisation</i><br>
<a href="#references"><b>References</b></a><br>

## Repository Folder Structure

```
├── assessment                                  <-- Main assessment folder
│   ├── ai_usage_log                                <-- AI usage log
│   ├── containers                                  <-- Docker container specifications
│   │   ├── daemonchild-jupyter-spark-3.5.0
│   │   └── daemonchild-jupyter-spark-4.2.0
│   ├── datasets                                    <-- Dataset folder
│   │   ├── kmeans
│   │   └── kmeans_pca
│   ├── git_log                                     <-- Git commit log
│   ├── notebooks                                   <-- Jupyter notebooks (Writ1)
│   │   ├── graphs                                      <-- Graph output
│   │   ├── images                                      <-- Images used in notebook
│   │   ├── maps                                        <-- Mapping output
│   │   └── utils                                       <-- Utils python library
│   └── writ2                                   <-- Writ2 Folder
├── scripts                                     <-- Helper Scripts
└── uni_documents                               <-- University assessment brief documents
```

---
# Running this Jupyter Notebook
There are several ways to run the code in this notebook.<br>
It can be used with a local instance of Spark, with a simulated local Cluster or with a full Spark Cluster implementation.

## Local Spark Instance

Provided that the computer viewing this notebook has the following prerequisites, it will be able to run the code directly:

- Java JRE (v17-v22 recommended due to security features in later JREs)
- PySpark libraries (any version)

To run the code locally, set the variable below to "local".

## Simulated Spark Cluster and Jupyter Notebook Server

To use a simulated cluster locally on this computer, you will need:

- Docker
- Internet Access to pull Docker images
- PySpark libraries (v3.5.0)

The simulated cluster creates a number of containers:

|Container Name|Role|Ports Exposed|Image|
|---|---|---|---|
|jupyter-spark|Jupyter Server and Spark Driver|8888/tcp,4040/tcp,4041/tcp|A custom built image based on Jupyter Base Notebook, Python 3.8|
|spark-master|Apache Spark Master| 8080/tcp |Apache official image, based on Spark 3.5.0 and Python 3.8|
|spark-worker-1|Apache Spark Worker| 8081/tcp| Apache official image, based on Spark 3.5.0 and Python 3.8|

Before running this notebook, it is necessary to run the Spark Cluster and Jupyter Notebook server.<br>
The Docker containers can be started using the accompanying docker-compose file. (See the 'containers' subfolder in this repository.)

Copy the 'dot-env-sample' file to .env, and then add a login secret for the Jupyter Server.<br>
Then run this command to start the containers:

``` 
docker compose -f 'assessment/docker-compose.yml' up -d --build 
```

Finally, you will need to run this notebook on the remote Jupyter server in your IDE.<br>
In VSCode, this is can be achieved using the "Select Kernel" option, followed by "Existing Jupyter Server".<br>
Set the ipykernel for this notebook to 'http://localhost:8888', using the password that you set in the step above.<br>
It is also possible to log into the notebook server directly on the same URL. This allows you to run this notebook within the server Web UI.

I have also created a custom Jupyter Server for version 4.2.0 of PySpark.<br>
Information about my public Docker images can be found on the Docker Hub:
https://hub.docker.com/repository/docker/daemonchild/jupyter-spark/general

![Docker Hub](images/docker_hub_images.png "My Custom Images on Docker Hub")<p>

These can be downloaded using `docker pull daemonchild\jupyter-spark:spark-3.5.0` or `docker pull daemonchild\jupyter-spark:spark-4.2.0`

## Physical Spark Cluster and Jupyter Notebook Server

This notebook can be run via a physical Spark Cluster.<br>
I built a physical cluster at home for this project.<br>

It contains three Worker nodes and a single larger node running both the Jupyter server (driver) and a Master deployment.<br>
For simplicity, each computer was installed with a base Alpine Linux image, and then Docker installed on top.<br>
The nodes were deployed as docker containers on each node to simplify library dependency management.<br>
A sample bash deployment script for a cluster is provided in the 'scripts' folder as 'deploy_spark_cluster.sh'.

## Set Cluster Parameters

### Cluster Mode

### Worker Memory

It is important to define the memory requirements for this Spark application.<br>
Remember to leave some overhead for Spark's code, around 1GB.

**Local Mode**
Set this to the maximum memory you can based on your local machine.

**Simulated Cluster**<br>
Set the following based on the memory allocated to the worker nodes in the .env file.<br>
NB: If you don't set a value in .env, the nodes will default to 4GB RAM per node. <br>

**Physical Cluster**<br>
Set the following based on the memory physically present on the worker nodes.<br>

---
# Initialise Notebook

This section sets up the notebook by importing Python functions used in this project.<br>
Additionally, it is necessary to check for the availability of the dataset in the appropriate folder. 

The .zip and .csv files that make up the dataset are too large be uploaded to GitHub without using the large file extension. 

If this notebook is being run on a remote Jupyter Server, change the working directory to ensure that requirements and libraries can be loaded.

## External Imports

## Internal Imports

I have written and improved the following useful libraries acrossthe course of my entire degree; some of this code has appeared in nearly all coursework.<br>
The code is in a python module called "utils" which is included in this repository.

Functions used in this notebook are "print_output", "check_internet" and the graphing functions.<br>
Providing the code in a library module allows me to keep the code in this notebook 'on task'.

## Graph Palettes

The choice of palette for the display of graphs is important.

The following code defines two palettes, one designed for on screen use, and the other for printed reports.<br>
The on screen palette borrows from City Bike's own website and logo colours.<br>
Graphs are bright, colourful and displayed on a dark background.

The palette for printed reports utilises a much lighter scheme, and a white background to minimise printer ink.

The GRAPH_MEDIA variable can be used to switch the palette that is in use.

---
# Task 1: Data Comprehension and Preparation

## Task 1a: Download and Ingest into Spark
> a)	Download all Citi Bike trip-history files for March–August 2026 and efficiently ingest them into a single distributed RDD or DataFrame using PySpark.

### Download of Source Datasets

First, I will check if CSV files already exist to save downloading again.<br>
The `check_for_csv_files` function is imported from my "utils" collection.

### Check for Internet connectivity

### Perform the download

### Connect to the Spark Cluster

Connect to the Spark instance depending on the option set above.<br>
For the physical and simulated cluster, it is necessary to define the local Python paths, as these differ on the Jupyter and Spark containers.

Optimisations:

> **spark.sql.shuffle.partitions** controls the number of partitions created during shuffle operations in Spark SQL and DataFrame queries, directly affecting task parallelism, memory usage, and shuffle efficiency.

> Best Practices for Tuning<br>
> Estimate Partition Size: A common guideline is to aim for 256 MB per partition, calculated as (available RAM per executor) / 256 MB. <br>
> This balances memory usage and task overhead.


https://spark.apache.org/docs/latest/sql-performance-tuning.html

### Import the Dataset from CSV

Initially, I loaded the CSV files into Spark using the "InferSchema" option.<br>
This requires that the dataset is loaded into memory immediately, and each column assessed to infer a data schema.<br>
Having printed out the schema, I have been able to define a schema here so that this initial loading process is more efficient.<br>
The principle of lazy evaluation means that no data moves from the Jupyter server (Driver) to the Master and Worker nodes until an action occurs on the data, such a count or groupby request.

This is the inferred schema from a previous data load:

```
root
 |-- ride_id: string (nullable = true)
 |-- rideable_type: string (nullable = true)
 |-- started_at: timestamp (nullable = true)
 |-- ended_at: timestamp (nullable = true)
 |-- start_station_name: string (nullable = true)
 |-- start_station_id: string (nullable = true)
 |-- end_station_name: string (nullable = true)
 |-- end_station_id: string (nullable = true)
 |-- start_lat: double (nullable = true)
 |-- start_lng: double (nullable = true)
 |-- end_lat: double (nullable = true)
 |-- end_lng: double (nullable = true)
 |-- member_casual: string (nullable = true)
 ```

### Initial Exploration of the Dataset

In this section, I explore the shape, size and average velocity of the dataset.<br>
I also explore the size of the data on disk and in memory (within Spark), and search for Null values.

Display a random sample of five rows from the dataset. This equates to running df.sample(5) for a Panda's dataframe.

Noted from the above:
- Variety in station IDs (numeric.numeric, alphanumeric descriptive)
- Lat/Long co-ordinates appear to be within sensible ranges for NYC

Size on disk:

Size in Memory:

Data Velocity Statistics:

This [Medium article](https://accredianpublication.medium.com/eda-with-pyspark-1f29b7d1618) by Accredian Publication (n.d.) discusses exploratory data analysis using PySpark.<br>
The following is based on their function for creating a table of null values.

The dataset has several columns with very small numbers of null values, here shown as absolute values and percentages:

The data in the Station ID feature appears to contain numeric and alphanumeric based IDs:

## Task 1b: Evaluation of the Dataset as "Big Data"

> b) Evaluate the dataset using the 5 Vs of Big Data (Volume, Velocity, Variety, Veracity and Value), considering the implications of its scale and characteristics for distributed processing.

### Volume

The first of the Five V's that are used to define Big Data is Volume. 

Volume refers to the scale and magnitude of data created, captured, stored, and processed. <br>
To determine whether the Citi Bike dataset meets the threshold of Big Data under this characteristic, I will evaluate both the number of records and the corresponding disk and memory footprint.

The dataset contains around 27 million records over 5 months, which equates to an average of 4.5 million per month, or 147 thousand per day. There are 13 features recorded per row.

The disk footprint for this data in CSV format is approximately 4.8 GB. This is approximately 195.2 bytes per record.

When parsed into PySpark memory as an uncompressed DataFrame the memory usage should increase. Both Python and Java have an overhead for string and datatime objects. These datastructres are stored as byte arrays, and there is an additional internal header overhead of around 50 bytes (Python). Furthermore, numeric values are represented as full 64-bit values. (GeeksforGeeks n.d.)

When loaded into Spark, memory consumption will typically exceed the raw CSV size due to schema metadata, internal binary representations, execution overheads, caching, and shuffle operations. The exact memory requirements depend on the transformations performed and the number of partitions used. However, Spark is conservative about reading data into memory. Spark uses lazy evaluation and query optimisation, allowing unnecessary columns to be excluded from many operations. This can significantly reduce memory consumption and I/O requirements. Conversely, complex operations such as machine learning (KMeans Clustering or similar) can use many more Gigabytes of memory due to the need to shuffle and copy dataframes between nodes.

The 27.1 million records can easily sit on a modern disk, and in the memory of a modern workstation. A workstation with 32GB RAM and 8 cores could be made to cope with this dataset  if techniques such as data type optimisation and chunking are used. Although tools such as Pandas can analyse datasets of this size on sufficiently capable hardware, memory requirements and processing times increase significantly as dataset grows, particularly during grouping, joins, aggregations and machine-learning workflows. At best performance will be slow. (Pandas Dev Team n.d.)

Spark divides the 27.1 million records across the worker nodes in a horizontal manner, but not necessarily in equal proporations. Spark distributes the dataset across multiple partitions, allowing tasks to execute in parallel. However, mistakes in partitioning strategies can lead to skew, where some workers process disproportionately large partitions and become performance bottlenecks. It is possible to force Spark to repartition in the data.

A high record volume impacts wide transformation operations such as groupBy or join, where millions of records must be shuffled back and forth across the inter-worker network layer. Shuffle operations are often among the most expensive Spark transformations because they require data redistribution, network transfers, serialisation and temporary storage. Consequently, execution time may be influenced more by the number of shuffle operations than by dataset size alone. Therefore, Spark attempts to schedule compute tasks on worker nodes that already hold the relevant data. This concept, known as data locality, reduces network transfer costs and becomes increasingly important as dataset volume grows.

In the local container based simulated Spark cluster created to demonstrate the concepts of this project, this means even more in-memory operations as the worker containers are on the same physical system.

To handle a bigger slice of the available Citibike trip data from 5 months to, say, a multi-year historical analysis containing hundreds of millions of rows, the Spark architecture relies on horizontal scaling through adding worker nodes rather than vertical hardware upgrades - and these nodes should be on different physical hardware in a realworld scenario!

While the dataset clearly exceeds the scale at which traditional spreadsheet-based analysis is practical, whether it qualifies as "Big Data" depends on available hardware and analytical requirements. The dataset remains manageable on modern high-memory systems, but distributed processing becomes increasingly suitable for iterative analytics, large joins, the application of machine learning models, and future expansion to multi-year datasets.

It is important to note that very few organisations in the field put actual volumetric figures to define "Big Data". Any attempt to do so would be almost immediately outdated, and seem 'small' within a short timeframe. Rather, "Big" implies significance, complexity and challenge. (Ward 2013)

### Velocity

In terms of Big Data, the Velocity characteristic relates to the rate at which data is created, transmitted and processed. The dataset being used in this project contains events created by hirers/riders in real-time through the day.

The time period from March to August is date up of six months, inclusive.<br>
That is 184 days, 4,416 hours and 264,960 minutes.<br>
To gain an understanding of the velocity of the data, I have calculated the mean volume of data over these time periods:

|Feature|Value|
|---|---|
|Mean Monthly trips|4,520,807|
|Mean daily trips|147,417|
|Mean hourly trips| 6,142|
|Mean trips per minute| 102|

The average rate of approximately 102 trips per minute provides a broad indication of the rate of data generation. However, velocity is more about the peak and burst rates rather than long-term averages. The data exhibits significant variation between busy commuting periods and quieter overnight hours. Furthermore, the summer months are much more suitable for casual bike trips than the depths of a New York winter.

Although trip events are generated continuously, the observed average event rate is modest when compared with large-scale streaming applications such as social media or telecommunications platforms. According to the 12th Edition of the Data Never Sleeps infographic, in 2023/24, every second saw 852 AirBnB bookings, 16,000 TikTok videos uploaded, 3.4 million YouTube video views and 139 million reels played on FaceBook and Instagram (Domo 2024).

In daily operations, Citi Bike must be capable of processing a constant flow of data from thousands of sources across the city. The operational Citi Bike system likely receives a continuous stream of trip, location and user transaction data. These flows of data must be collated and combined into a data log as provided in the dataset to be processed by the project. The public dataset may not include examples of all collected data points for reasons of data security and privacy. The operational Citi Bike platform is likely to rely on stream-processing or event-driven architectures capable of handling large numbers of concurrent events. However, the details of the production environment are not publicly available and therefore cannot be evaluated directly.

It is important to note that this project is able to process the data from static CSV files rather than ingesting data flows from sensors and logging devices across New York City. This changes the nature of the problem from a dynamic, constant flow of data to static batch processing on a dataset of known size and volume. Apache Spark supports both batch processing and streaming. Whilst this project utilises batch processing through static CSV files, the same framework could be extended using Spark streaming to process trip events as they arrive in near real time.

Because the complete dataset is available before analysis begins, this project represents a great example of distributed batch-processing. Unlike streaming systems, batch-processing analytic workflows must prioritise throughput and scalability over low-latency event processing. In batch systems, overall processing efficiency (throughput) is usually more important than the time taken to process an individual event (latency).

From the perspective of this specific project, velocity is less significant than volume, as analysis is performed on historical CSV extracts rather than live streaming data. Regardless, the underlying Citi Bike system likely generates a continuous flow of events that would benefit from scalable stream-processing architectures in an operational environment. Consequently, Velocity is a characteristic of the data-generation process more than the analytical process undertaken within this project.

### Variety

Variety refers to the diversity and complexity of the data sources. In Big Data, data can be highly structured database tables, semi-structured (JSON, XML) and unstructured formats such as text, images, video and audio. (Katal 2013)

To evaluate the structural variety of the Citi Bike dataset, I will examine the schema definition and field data types.

 In the raw dataset, there are 13 features.


 | Feature Name | PySpark Data Type | Representation | Data Type |
| :--- | :--- | :--- | :--- |
| `ride_id` | StringType | UUID | Primary Key |
| `rideable_type` | StringType | Vehicle Type (classic_bike or electric_bike) | Categorical |
| `started_at`, `ended_at` | TimestampType | Datetime (YYYY-MM-DD HH:MM:SS), UNIX Epoch | Continuous (Temporal) |
| `start_station_name`, `end_station_name` | StringType | Text Labels | Categorical |
| `start_station_id, end_station_id` | StringType | Text and/or Numeric IDs | Categorical |
| `start_lat`, `start_lng`, `end_lat`, `end_lng` | DoubleType | Geographic Coordinates | Continuous (Geospatial) |
| `member_casual` | StringType | User Type (member or casual) | Categorical  |

The CSV layout provides the data in a table structure. However, the dataset has several complexities.

It contains both time and position data together. The timestamps for the start and end of each trip are combined with geospatial data (latitude and longitude values). <br>This allows for not only position mapping, but mapping over time. Also possible are route and distance analysis. 

Station identifiers vary from stations which utilise numeric keys (for example: 6140.05), while newer or temporary dockless hubs use alphanumeric hashes or string formats (e.g., HB102). This format requires handling as StringType within PySpark.

The complexity of the data is not to the same level as social media feeds such as FaceBook, Instagram or 'X' feeds, which might include text, images, audio and video data. Although the dataset contains categorical, temporal and geospatial attributes, all records are stored within a single structured CSV schema. The Citi Bike data exhibits moderate variety. The diversity in the dataset arises from the data type and meaning of features rather than from multiple diverse data formats.

The variety of feature types increases preprocessing complexity within Spark. Timestamp fields require conversion and temporal feature engineering. Categorical fields may require encoding for machine learning tasks, and geospatial fields require validation and specialised calculations for distance or route based analysis. Geospatial fields also bring complexity because proximity, distance and spatial clustering are not directly represented by the raw coordinate values. Latitude and longitude are just raw measurements which don't directly tell a machine learning algorithm anything about how locations physically relate to one another.

This means that multiple transformation stages are needed before the data can be used for clustering and machine learning modelling.

Additional variety could be introduced by integrating and linking with external datasets such as weather records, public transport data, tourist statistics, or demographic information about New York City. These datasets would introduce further data formats, schemas and preprocessing requirements.

Overall, the Citi Bike dataset demonstrates a moderate degree of variety. Whilst it lacks the multiple file formats and unstructured textual, image and video content often associated with social media, it combines categorical, temporal and geospatial information within a single schema. The resulting analytical complexity requires a range of preprocessing techniques within Spark before meaningful exploratory analysis, clustering and predictive modelling can be performed.

### Veracity

In terms of Big Data, the term Veracity addresses data integrity, noise, and data quality, which might be summarised as 'trustworthiness'. 
<br>High volumes of data with poor veracity may have little practical value.

In the Citibike datset, Veracity issues are likely to arise from hardware/sensor malfunctions, stolen, lost or unreturned bikes, and GPS location drift. 

> GPS-enabled smartphones are typically accurate to within a 4.9 m (16 ft.) radius under open sky. <br>
However, their accuracy worsens near buildings, bridges, and trees. <br>

(GPS.gov n.d.)

Therefore, minor variation in recorded bike locations should be expected, and does not necessarily represent poor data quality. Differences between recorded and actual position may instead reflect the inherent uncertainty of GPS measurements. Differences of a few tens of metres would be an operational problem, and do not realistically impact meaningful analysis of the dataset. 

While some features (`ride_id`, `started_at`, `ended_at`, `member_casual`, `start_lat`, `start_lng`) are 100% complete, end-station features (`end_station_name`, `end_station_id`, `end_lat`, `end_lng`) contain missing values. These missing values may reflect operational issues such as incomplete trip records, docking anomalies, data-collection failures or other real-world events. The exact cause cannot be determined from the dataset alone.

The following tables summarise the missing data:

||ride_id|rideable_type|started_at|ended_at|start_station_name|start_station_id|
|---|---|---|---|---|---|---|
|Null Values|      0|            0|         0|       0|             15073|           15073| 
|Percentage| 0.0%| 0.0%| 0.0%| 0.0%| 0.06%| 0.06%|

<br>

||end_station_name|end_station_id|start_lat|start_lng|end_lat|end_lng|member_casual|
|---|---|---|---|---|---|---|---|
|Null Values|           70689|         75471|    15073|    15073|  75320|  75320|            0|
|Percentage|             0.26%|          0.28%|     0.06%|     0.06%|   0.28%|   0.28%|          0.0%|

A threshold of 24 hours was used to identify unusually long trips. According to NYC 311 (n.d.), bikes not returned within 24 hours may be considered lost and may incur additional fees. Whilst some journeys exceeding this duration may be legitimate, trips longer than 24 hours are likely to represent lost, stolen or damaged bikes or other operational anomalies. In an operational sense, such records specifically require further investigation.


|Total 0 or Negative Trip Duration|Total > 24 hours|Minimum Duration (mins)|Max Duration (mins)|Mean Duration (mins)|
|---|---|---|---|---|
|182|5965|-57.25|1559.93|13.58|


The detected anomaly rates are relatively low compared with the total dataset size. Only 182 out of 27 million records contained impossible trip durations, whilst missing end-station information affected less than 0.3% of journeys. This suggests that overall data quality is high. Preprocessing will be necessary to prevent anomalous records from influencing results.

Data quality issues become increasingly significant in distributed environments. Invalid records can be copied across multiple worker nodes. Poor data that is included in the dataset can affect the results of aggregations and machine learning workflows. Consequently, detecting and correcting veracity issues early reduces unnecessary computation, memory consumption and shuffle operations, whilst improving the reliability of subsequent analysis.

Overall, the Citi Bike dataset demonstrates high veracity. Although a small number of anomalies and incomplete records exist, the low error rate suggests that the dataset is sufficiently trustworthy, provided appropriate preprocessing is undertaken.

### Value

The dataset has value for Citi Bike for asset tracking and accounting. It allows them to locate bikes for maintenance purposes, as well as helping in tracking down missing bikes. This information is also valuable for enhancing user experience, calculating surge pricing (and corresponding discounts). Knowing where bikes are most often needed at specific times of th eday can allow for company operatives to relocate bikes as needed to meet demand.

The dataset also value for the local government of the City of New York, as it provides insights into one of the transport options available to residents and vistors. By analysing this data, city planners can make informed decisions about infrastructure improvements, bike lane usage, and public transport options. 

Additionally, the data can help identify trends in commuting behaviour, peak usage times, and areas with high demand for bikes usage. Both the local government and Citibike could use the data for promoting sustainable low carbon transport options in the city.

Data has been made available from the inception of the service in 2013 until the present day. The historical nature of the data has value for making predictions about future behaviours and needs. Machine learning models can be trained to forecast future demand, identify areas likely to experience bike shortages at differnet times of the day, month or year, and support subsequent redistribution of bikes across the network.

The dataset is publically available, and contains over a decade of real-world data that can be used by researchers studying sustainable transport, city-wide mobility and travel infrastructure. Other cities considering such a scheme can infer successes and potential issues from this dataset. 

For all the use-cases discussed, the veracity of the data is important. The value of this dataset is dependent on its accuracy and completeness. Any systemic issues, such as inaccurate coordinates, errors in timestamps, or missing information would reduce the confidence (and therefore value) in the data for use in any of these scenarios.

The large volume of records limits the practical value of the dataset unless it can be processed efficiently. Distributed platforms such as Apache Spark increase the value in the data by enabling large-scale aggregation, clustering and predictive modelling to be performed. It is important to note that not every column has the same inherent value; internal markers such as station IDs or ride_id are useful in an operational sense, but are unlikely to provide meaning to a machine learning algorithm, and can be removed without impact to analysis. This saves memory, processing and shuffle time.

There is cetainly Value in this dataset, making it worth processing both in real time (rebalancing of bike locations to meet surge demand) and later analytics (informing city planning).

## Task 1c: Preprocessing

> Preprocess the dataset by:

> - removing unnecessary columns and duplicates;
> - handling missing and inconsistent values;
> - converting timestamps and deriving relevant temporal features;
> - validating geographical and trip-duration data;
> - normalising/scaling features and addressing outliers where appropriate.

NB: Discussion and justification of each of these steps is given in Task 1d, below the code in this task.<br>

It should also be noted that the following is not the most efficient way to create a pipeline for preprocessing this dataset.<br>
Ideally, each of the various transformations (filters, drops etc) would be carried out one after the other *before* an action such as a count is carried out.<br>
That would allow Spark to create and adjust a DAG to order the operations optimally.<br> 
The code below  is deliberately split into multiple cells, each performing a count to show how the dataset is being modified; <br>operationally, these counts would be removed and the process would be much quickerm and more efficient.

### Processing Timestamps

To start, I will process the timestamps to ensure that they are valid.

### Remove Null Values in Critical Columns

If there is no ride_id, started_at, ended_at values, there is no journey.

### Extract Stations into a single pandas dataframe

### Filtering Test Stations

https://observablehq.com/@benoldenburg/nyc-citi-bike-stations

### Feature Engineering of Temporal Features

The timestamp columns are here processed to split out the following:

- hour_start (0-23)
- hour_end   (0-23)
- day_of_week_start (0-7)
- day_of_week_end (0-7)
- day_of_week_start_name (Monday - Sunday)
- day_of_week_end_name (Monday - Sunday)
- month_start (1-12)
- month_end   (1-12)
- month_start_name (January - December)
- month_end_name (January - December)
- year (2026)

Although it seems odd that a ride could start in one month and end in another, there are just under 4000 rows where this is the case.

Check for rides that start in one month and end in the next.

### Filter Invalid Trip Durations

The following filters out the trips with invalid durations, that is those shorter than one minute and longer than a given number of hours.<br> 
This is set to 24 hours because the Citi Bike rules state that a bike is considered lost after 24 hours. (NYC 311 n.d.)

A second dataframe is created that includes all trips that are longer than one minute whatever their eventual duration.<br>
This is used in Task 2, Question 4 for analysis of lost bikes.

### Flag Outlier Durations

### Drop Duplicates

The primary key for the dataset is the ride_id field. <br>Removing rows where this is duplicated eliminates redundancy generated by potential data collection pipeline retries, network glitches, or operational errors. 

### Filter Out-of-bounds Trips

Filter geographical outliers using bounding box around New York City.<br>

> "a generous bounding box enclosing all five NYC boroughs: 40.915256 N to 40.496044 N and 73.700272 W to 74.255735 W"<br>
(Relia 2018)

The following code should **not** remove any rows as a quick manual check shows that all the data in the dataset resides inside the arguably generous bounding box.<br>However, should the dataset scope be increased to include a larger slice of the Citi Bike data in a future project, then this code will remove any rows that lie outside of the NYC boundaries.

### Validate that data is within date boundaries

The started date is used (and not the end date) to filter all journeys that start before the published time frame. <br>
If the end_date feature were filtered in the same way, then any journey that started before, but ends after midnight on the 31st August would be dropped - this is not the intention.

### Filter Null Values

Here I am filtering out null values in critical fields. From previous analysis above, it is known that most columns do not have null values:

||ride_id|rideable_type|started_at|ended_at|start_station_name|start_station_id|
|---|---|---|---|---|---|---|
|Null Values|      0|            0|         0|       0|             15073|           15073| 
|Percentage| 0.0%| 0.0%| 0.0%| 0.0%| 0.06%| 0.06%|

<br>

||end_station_name|end_station_id|start_lat|start_lng|end_lat|end_lng|member_casual|
|---|---|---|---|---|---|---|---|
|Null Values|           70689|         75471|    15073|    15073|  75320|  75320|            0|
|Percentage|             0.26%|          0.28%|     0.06%|     0.06%|   0.28%|   0.28%|          0.0%|

The features for a journey's end (end_lat, end_lng, ended_at and end_station_id) may be null and still indicate a useful record.<br> 
These would indicate where a bike has been lost, stolen or has not been returned to a valid docking station.

### Feature Engineering of Geospatial Features

Accurately calculating the distance between two points on the Earth's surface requires the Haversine formula.
As the distances are quite small, assuming that the points are on a flat plane would probably give a reasonably close approximation.<br>

There are two versions of the function - one using numpy functions, and one using native pyspark maths functions:

Apply the function to the dataset:

Sanity checks:

These journeys seem to be quite long, but NYC is quite a large area of land:

> The total area of the five boroughs that make up New York City is about 320 sq miles; the longest distance between its boundaries, from the northeast to the southwest, is about 35 miles. (WalksDevour 2023)

35 miles is approximately 56Km.

Here, I will draw a binned view of the distribution. The bins are defined within Spark.<br>
The "when" comparisons stop at the first condition that is matched, which is efficient.

### Remove Columns

As stated previously, not every column has the same inherent value; internal markers such as station IDs or ride_id are useful in an operational sense, but are unlikely to provide meaning to a machine learning algorithm, and can be removed without impact to analysis. ID values are also not meaningful to non-employee humans that may read tables and graphs; the station_id features in particular are proxy data for the included descriptive station_names that humans can appreciate.

Moreover, removal saves memory, processing and shuffle time.

### Summarise the final validated dataset

Before continuing, the validated dataset above is cached (persisted) through node persistence into MEMORY_ONLY. This will improve the performance of the Spark cluster as it will avoid reimplementing the DAG lineage tree from scratch for every single operation. The trade off is that the cluster will need to retain the data in memory. This would be a considerable potential issue for multi-user clusters that are processing several jobs at the same time.

## Task 1d: Data-Preparation Decisions and Implications

> Document and justify data-preparation decisions, including their implications for subsequent EDA, clustering and prediction.

The intention of the pre-processing steps taken above was to build a robust pipeline for the dataset provided. As discussed previously, the dataset has many of the charateristics that denote 'Big Data' with respect to the Five V's. During the processing of this data, I have considered scenarios where the dataset to be used is expanded from six months of CSV files to a multi-year historical study. Some of the steps carried out - such as checking for outliers, that the data lies within suitable dates, null values, and out-of-bounds location points - may have different outcomes in a different slice of the total Citi Bike data that has been made available on their website.

All preprocessing operations were implemented as Spark transformations so that the workflow remains reproducible and can be rerun against future Citi Bike datasets  without any changes.

It is intended that the data set is ready for Exploratory Data Analysis (EDA), clustering, and predictive modeling, with the exception of Vectorisation, Scaling and One-Hot Encoding. These tasks were deliberately postponed until the clustering task later in the project because scaling requirements depend upon the specific machine-learning algorithm being applied, and the features being analysed. Scaling features prematurely could also adversely affect interpretation during exploratory analysis.

In a distributed environment like Spark, data cleaning isn’t just about improving data quality. It also aids cluster efficiency, memory management, shuffle and network traffic minimisation.


### Dropping Duplicate Rows

Removing exact duplicate rows eliminates redundancy generated by potential data collection pipeline retries, network glitches, or operational errors. Out of 27 million rows, there were only around 500 duplicated "ride_id"s, which is practically negligible. Removal poses no implications for large scale analytical questions using grouping and aggregation actions. Citi Bike themselves would likely be very interested in this data to investigate how such log entries occurred.

Removal ensures that counts of trips are mathematically accurate without artificial inflation, albeit by a very small number. For machine learning (clustering) processes, removing duplicates prevents these rows from creating artificial high-density within clusters and stops bias.

There is also a processing implication for Spark - the more rows, the more processing will be required, with potential overheads for shuffle. The smaller the dataset, the less wasted memory and CPU time. 

### Filtering Null Values

Filtering records with missing critical attributes, such as start point station IDs, timestamps, or geographic coordinates, safeguards the integrity and veracity of the dataset. It is likely that in the case of the columns that I filtered, an incomplete record has been entered into the log because of an operational issue. Missing values in some other fields may be indicative of other problems, for example a missing end time may mean that the bike was never returned at all. The choice of columns to be filtered for null values was made on the basis of likely failure vs the usefulness of analysis of missing values.

In EDA terms, this filtering prevents distortion in summary statistics, and missing values on charts. Missing location data can cause rendering errors in geospatial visualisation; a null value for longitude interpreted as a zero would place the location on the Greenwich meridian. For clustering purposes, eliminating nulls is mandatory because distributed machine learning algorithms don't handle missing values properly, thus preventing runtime errors or strange results.

Imputation of missing values was not considered appropriate because most missing values occurred within identifiers and location fields where substituting artificial values could introduce errors and bias. Moreover, as stated, the lack of information in some of these fields is of interest in itself.

### Engineered Temporal Features

Extracting features such as hour of day, day of week, month, converts raw UNIX epoch timestamps into structured variables. This allows analysis of real-world concepts such as commuter vs leisure peaks and seasonal trends. 

For clustering, temporal features serve as core predictive inputs for several reasons, including classifying user types, and grouping stations by usage profiles. For example, if raw timestamps are used, then a clustering algorithm cannot 'see' a daily timeslot as being a cyclical value; there is a huge distance between the same hour of the day in a series of UNIX epoch times. Additional encoding will be required as a consine encoded value to bring hours 0 and 23 close together as they are in reality.

The dataset grew wider by a large number of derived columns. This means that there are implications for memory usage. However, as it is possible to select individual features to work with when performing grouby or aggregation actions, efficient use of the dataset should not result in excessive problems.

### Validation of Geographic Coordinates

Restricting GPS coordinates to the strict geographic bounding box of New York City removes problems caused by hardware errors, GPS drift, and erroneous station entries (perhaps caused by test or maintenance locations creeping into the data log). As it happens, all values in the slice of the dataset being used in this project were with the arguably "generous boundaries" for NYC proposed by Relia et al (2018).

For further EDA this ensures that geospatial plots, such as Folium hot-spot mapping, remain centered on NYC without extreme outliers. In terms of clustering,  geographic filtering ensures that spatial clustering algorithms (such as DBSCAN or K-Means) can compute accurate spatial centroids rather than being skewed by  outliers.

### Validate Data is within Date Boundaries

Ensuring that trips fall strictly within the defined timeframe discards any odd legacy log entries or future-dated logging errors. 

This guarantees consistency across comparative charts and in aggregate calculations. If prices changed over time, then calculations about revenue or late return fees may be made inaccurate by log entires from the wrong timeframe. Regarding clustering, boundary validation prevents temporal data leakage and ensures that predictive models are trained exclusively on data reflecting current operational parameters.

A very small number of entries were filtered by this stage.

### Filtering Invalid Trip Durations

Creating the duration_min feature from the start and end timestamps allows for simple filtering of impossible negative or unusually long trips.

Removing negative durations, very short trips, and extreme outliers ensures data realism. Very short-durations may reflect accidental unlocks, aborted journeys or equipment glithces or recording anomalies. For EDA, this allows duration binning and anomaly detection as well as users who are late to return their bikes. The data is reshaped to accurately reflect and model for human behaviour. For clustering puposes, eliminating extreme duration skewness prevents ML models from suffering under heavy-tailed distributions and stops distance-based clustering from misinterpreting abandoned bike outliers.

Only very short and the very longest of trips were removed at this stage, allowing for a specific EDA question about fees and lost bikes to be carried out. More trips were filtered for the clustering tasks.

### Feature Engineering of Geospatial Features

Calculating Haversine distances between start and end coordinates translates coordinates into meaningful linear distances. This new feature has a physical meaning in the real world, especially when combined with the trip duration. As the distances involved are relatively short, a 

In EDA, this enables direct comparison between straight-line distance and trip duration to identify indirect routes and/or scenic leisure trips. In terms of clustering, distance metrics act as useful numerical features for predicting late-fee probabilities and clustering stations by typical trip radius.

### Removed Unwanted Columns

Stripping away operational metadata and redundant columns reduces memory and shuffle overhead across the Spark cluster. Reducing the dataset width also decreases serialisation and network traffic during distributed processing. For EDA this allows readability during dataframe inspections. For clustering tasks, dropping irrelevant columns reduces dimensionality, speeds up matrix transformations, and prevents noise from degrading model accuracy. 

### Implications for Spark

The work carried out in preprocessing has a number of implications for distributed analysis using Spark.

Filtered null values, out-of-bounds coordinates, invalid dates, and bad trip durations early in the pipeline allows Spark to reduce the volume of data read from disk into memory and unnecessary network I/O across cluster worker nodes. Filter transformations are 'narrow' transformations, and as such do not cause any shuffle to occur; these operate within indidivual partitions without requiring data to be transferred across the network.

Operations like 'withColumn', 'when', 'filter' and the applications of the Haversine distance function are also narrow transformations. This means that processing is deferred until actions like aggregation or grouping occurs. 

Unfortunately, this notebook specifically breaks this flow by asking Spark to count the number of rows in the dataset after each operation. This is for transparency and exploratory reasons for this project. In a production data-prep pipeline, these transformations would be laid on top of each other without an action like 'count' being carried out. The entire data-prep section of the notebook would run in seconds while Spark plans via a DAG (Directed Acyclic Graph), creating a lineage of required actions.

Finally, the modified Dataframe was Persisted into Memory to speed up analysis in answering EDA questions and performing machine learning calculations. Repeating actions without caching causes Spark to re-evaluate the entire data-prep and filtering pipeline from scratch each time. Placing the dataframe into a memory cache menas that Spark can then read a 'frozen' dataframe directly from RAM rather than rebuilding the lineage DAG each time.

---
# Task 2: Exploratory Data Analysis (EDA) and Performance Optimisation

## Task 2a: Proposed Questions

> Formulate at least five exploratory questions across temporal, spatial, trip and user dimensions. 

### Q1. Demand Patterns and User Segmentation (Dynamic Pricing and Discounts)

Question: How do usage patterns by hour of day, day of week, and month differ significantly between members and casual customers, and how can these profiles inform targeted surge pricing or discount models?

### Q2. Vehicle Dynamics: Electric vs. Classic Bikes
Question: What are the behavioral discrepancies between electric and classic bikes (rideable_type) regarding trip distance, duration, and user type preferences?

### Q3. Hotspots Through Time and Space
Question: Which stations experience the highest traffic density, and how do these primary hotspots shift across morning/evening commutes versus weekend leisure periods?

### Q4. Duration Anomalies and Asset Vulnerability Risk
Question: Can statistical outliers in trip duration, combined with station patterns, isolate potential asset loss, abandonment, or vandalism risks? What other potential benefits does Citi Bike receive from tracking late returns?

### Q5. Commuter Routines vs. Recreational Exploration
Question: How do spatial trajectories and round-trip frequencies distinguish between routine commuter workflows (members) and tourist or recreational exploration (casual users)?

## Tasks 2b-e:

The following tasks will be carried out for each of the questions proposed above, within each question.<br>
Parts b and d will be inherent in the answering of the question and will come first, then the analysis in parts c and e will follow.

> b) Use PySpark transformations and actions, including operations likely to trigger shuffles such as groupBy, joins, distinct and orderBy.

> c) Evaluate performance implications of distributed operations and implement optimisation strategies involving partitioning, caching, column pruning, Parquet and/or broadcast joins.

> d) Present findings using appropriate visualisations (Matplotlib/Seaborn, Tableau or equivalent).

> e) Critically discuss findings, limitations, scalability and performance trade-offs.

### Q1. Demand Patterns and User Segmentation (Dynamic Pricing and Discounts)

<font color=#ED6A24>Question: How do usage patterns by hour of day, day of week, and month differ significantly between members and casual customers, and how can these profiles inform targeted surge pricing or discount models?</font>

NB: the week starts on a Sunday in this dataset.

In these operations three groupBy operations are performed to aggregate the dataset based on whether the rider is a member or a casual customer.<br>
These are compared with hour of the day, day of the week and month.

It is important to note that Spark handles the large dataset and produces a smaller Pandas dataframe.<br>
The pandas dataframes are tiny compareed to the size of the full dataset.<br>
These small aggregations are manipulated further for plotting via my graphing functions (from the utils library).<br>

Here I have used the select function to shrink the dataset to just the columns required for the question. Pruning columns like this is an effective way to optimise the processing because keeping unneeded features around consumes RAM and inceases the data passed around in shuffles, leading to increased time for running the process. As data must also be serialised and deserialised when passed between nodes, there is an increased processing overhead for each network operation.

Pandas Pivot Tables:

The graphs are plotted first as multi series vertical bar charts:

The data can also be shown effectively in heatmaps. For each set, Spark does the heavy lifting and then passes the resultant small dataset to Pandas.

First, the groupby operations:

This function processes the heatmap data, and reindexes the columns/rows as needed to put days and month names in the correct order.

The following sets up each heatmap, and calls the above function to draw each set:

Finally, unpersist the subset dataframe, freeing up memory:

#### Analysis (Including Tasks C and E)

**Findings from Q1**

Behavioral Differences between Members vs. Casual Riders:

- Member graphs display high-volume peaks corresponding to standard commuter rush hours (0800-0900 and 1700–1800) and high utilisation of bikes across weekdays. The heatmaps in particular show concentrated blocks during morning and evening rush hours.
- Casual Riders exhibit a midday-to-evening curve peaking later in the day around 1300 to 1800, and spiking significantly on weekends in particular. This reflects leisure and recreational exploration rather than commuting.

Monthly & Seasonal Volume:

- Both user groups scale upward from March summer due to weather changes. 
- Casual riders make proportionally more rides during warmer summer weekends, peaking with Saturdays in August.
- Member volumes are more consistent across the entire workweek regardless of month.

Surge Pricing & Discount Models:

- Dynamic 'surge pricing' would work well for Casual users becasue they demonstrate flexible, recreational behaviour concentrated on weekend afternoons and summer months. Using congestion-based surge pricing per unlock, or higher per-minute rates around high-demand stations (such as at Central Park) during weekend peaks. (Hot spots are modelled in a different analysis question).
- This would be effective at ensuring that members can get access to bikes during the summer months where there may be conflict between casual use and the commute home.

Targeted Off-Peak Discounts for Members:

- To alleviate severe morning/evening commuter rush-hour bottlenecks, offer discount vouchers or credits for members who shift their commutes slightly outside peak hours (before 0730 or after 1830) or use less congested docking stations during core commuter hours. 
- Citi Bike could also consider discount 'per minute rates' for members at weekends to encourage more tourism from this cohort.

Manual Rebalancing Credits:

Citi Bike could also reduce the need to deploy asset rebalancing using their own operatives by offering discount vouchers or credits to encourage all users alike to undock bikes from saturated stations during peak windows and then dock them at residential or edge stations. This would potentially mean less rebalancing is needed ready for the next day.

**Task C**
> c) Evaluate performance implications of distributed operations and implement optimisation strategies involving partitioning, caching, column pruning, Parquet and/or broadcast joins.

Using groupBy operations across hour_start, day_of_week_start_name, and month_start_name combined with the member_casual column triggers wide transformations that network shuffles across cluster workers and partitions. To execute these analytical groupings efficiently, the following optimisation strategies were implemented:

Column Pruning:

- A number of columns were removed from the source dataset during data preprocessing steps as discussed previsouly. 
- Prior to executing any aggregations, columns not useful to answering the specific question were dropped. The subset dataframe used for this question contained only four features. 
- Pruning columns early minimises the memory footprint of the dataset in the worker node JVM. This aims to prevent memory pressure and reduces the volume of data serialised across network during wide shuffle operations. 

Dataset Caching (Persist):

- Because the subset dataset (df_q1) is queried multiple times to generate separate hourly, daily, and monthly aggregations, it was cached in cluster memory using persist(StorageLevel.MEMORY_ONLY). 
- The reduced size of this pruned dataset allows for this to be kept in memory more easily.
- Without persistence, Spark's lazy evaluation and DAG lineage would re-read the CSV files and re-execute preceding preprocessing steps for every individual .groupBy() action. 
- Caching ensures subsequent aggregation queries read straight from RAM, improving processing time dramatically.
- The dataframe was also 'unpersisted' at the end of the analysis to free up memory for the next analysis question.

**Task E**
> e) Critically discuss findings, limitations, scalability and performance trade-offs.

Distributed Scalability Trade-Offs

Wide Transformations: 

- The main performance challenge in Q1 lies in the transition from narrow preprocessing steps to wide groupBy aggregations. 
- Grouping by several attributes forces Spark to execute a shuffle, which means moving data across the network so all rows sharing the same key end up on the same worker node. 
- As this dataset volume includes tens of millions of rides, the network I/O during this shuffle phase is likely to be the greatest bottleneck, although the serialisation and deserialisation of the data at each endpoint node also requires CPU activity.

Memory vs. Recomputation Trade-Off: 

- Caching the dataframe speeds up aggregation times from minutes to seconds, but brings a memory utilisation trade-off. If the cached dataset exceeds available worker node RAM, Spark is forced to spill partitions to local disk.
- Moving data to local disk is always a performance bottleneck, even where local disk is SSD-based storage. 
- This is more likely to happen when the Spark cluster has been scaled horizontally with many small nodes with little memory, rather than with a smaller number of larger, better specified computers.

---
### Q2: Vehicle Dynamics: Electric vs. Classic Bikes
<font color=#ED6A24>Question: What are the behavioral discrepancies between electric and classic bikes (rideable_type) regarding trip distance, duration, and user type preferences?</font>

As in the previous question, the columns included in the dataset are pruned here to include only those needed. Performance will be increased for the same reasons.

This analysis will be achieved by comparing the straight-line (Haversine) distance against the duration of the trips. Grouping these metrics by rideable_type and member_casual will show whether electric bikes enable longer journeys and/or faster speeds.

Firstly, here is a simple analysis of the split of ride types within the data:

The question can be answered by grouping the data as follows, and creating average duration and length values.<br>
Spark is used to carry out the heavy work across the dataset, and the small result dataframe is exported to Pandas.

The next stage is to use pandas to pivot the dataframe to slice the data in two directions - by bike type, and by user type. The data is the same, but is presented with a different focus.

The next view of the data involves a review of the average distance and duration with respect to the type of bike.

The final analysis uses a bubble charts to split up this data. This aggregation is grouped slightly diffently, using the start hour:

Plot the bubble charts using my graphing function:

#### Analysis (Including Tasks C and E)

**Findings from Q2**

User Bike Choice:

- The rideable type distribution reveals a heavy overall choice of electric options, with 72.5% of total trips compared to 27.5% for classic bikes.
- Both classic and electric heatmaps show an identical structure during weekday rush hours, however, electric bikes exhibit a much higher overall density across all hours. This shows that they have become the default choice.
- There is no way to know what percentage of classic vs electric bikes makes up the actual physical fleet using this dataset, only what type is used for a trip.


Distance & Duration Analysis:

- Electric Bikes appear to facilitate longer ranges across both user types. Trips involving electric bikes consistently record longer mean distances than classic bikes, per the table below. This indicates that electric bike use lowers friction, enabling users to undertake more ambitious journeys. 

| User Type | Bike Type | Avg Distance |
|---|---|---|
| Casual | Classic | 2.1km |
| Casual | Electric | 2.6km |
| Member | Classic | 1.7km |
| Member | Electric | 2.5km |

- Duration vs. Distance: Despite covering greater physical distances, electric bike trips have *shorter* average durations for casual riders and identical durations for members. This likely shows that electric bikes allow higher average travel speeds, reducing journey time for longer physical trips.

| User Type | Bike Type | Avg Duration |
|---|---|---|
| Casual | Classic | 23 min|
| Casual | Electric | 17 min |
| Member | Classic | 11 min |
| Member | Electric | 11 min |

- Electric bikes consistently result in significantly higher mean speeds across both user segments:

| User Type | Bike Type | Avg Speed |
|---|---|---|
| Casual | Classic | 95 m/min |
| Casual | Electric | 149 m/min |
| Member | Classic | 149 m/min  |
| Member | Electric | 214 m/min |

- Members consistently travel faster than casual users regardless of bike type. This reflects commuter familiarity, optimised routes, and riding faster physically compared to casual riders. This makes sense as the average trip time for tourist also includes stopping to take a photograph, or enjoy a view, while commuters are focused on getting to work on time.
- The hourly bubble chart of mean speed reveals a striking orange-hued peak for electric bikes around 0600 to 0900, where average speeds reach their highest values. This morning spike indicates that commuters using electric bikes during rush hour operate with high urgency and direct point-to-point routing, whereas trips later in the day show a more leisurely pace.

**Task C**
> c) Evaluate performance implications of distributed operations and implement optimisation strategies involving partitioning, caching, column pruning, Parquet and/or broadcast joins.

Using groupBy operations across hour_start, day_of_week_start_name, combined with the rideable_type and member_casual columns triggers wide transformations that network shuffles across cluster workers and partitions. To execute these analytical groupings efficiently, the following optimisation strategies were implemented:

Column Pruning:

- A number of columns were removed from the source dataset during data preprocessing steps as discussed previously. 
- Prior to executing any aggregations, columns not useful to answering the specific question were dropped. The subset dataframe used for this question contained only six features. 
- Pruning columns early minimises the memory footprint of the dataset in the worker node JVM. This aims to prevent memory pressure and reduces the volume of data serialised across network during wide shuffle operations. 

Dataset Caching (Persist):

- Because the subset dataset (df_q2) is queried multiple times to generate separate hourly, daily, and monthly aggregations, it was cached in cluster memory using `persist(StorageLevel.MEMORY_ONLY)`. 
- The reduced size of this pruned dataset allows for this to be kept in memory more easily.
- Without persistence, Spark's lazy evaluation and DAG lineage would re-read the CSV files and re-execute preceding preprocessing steps for every individual groupBy action. 
- Caching ensures subsequent aggregation queries read straight from RAM, improving processing time dramatically.
- The dataframe was also 'unpersisted' at the end of the analysis to free up memory for the next analysis question.

Pandas Interoperability:

- Executing the groupBy and mean calculations on the distributed PySpark cluster nodes before converting the results to a Pandas dataframe ensures that heavy memory and CPU loads are handled by the cluster workers rather than causing issues for the local driver node. 
- The resultant pandas dataframe is very small and can be pivoted or modified as required with little overhead.

**Task E**
> e) Critically discuss findings, limitations, scalability and performance trade-offs.

Distributed Scalability Trade-Offs

Wide Transformations: 

- As for the previous question, the main performance challenge in Q2 lies in the transition from narrow preprocessing steps to wide groupBy aggregations. In addition, additional calculations were carried out within the 'agg' function to generate features such as average trip length and duration.
- Grouping by several attributes forces Spark to execute a shuffle, which means moving data across the network so all rows sharing the same key end up on the same worker node. 
- As this dataset volume includes tens of millions of rides, the network I/O during this shuffle phase is likely to be the greatest bottleneck, although the serialisation and deserialisation of the data at each endpoint node also requires CPU activity.

Memory vs. Recomputation Trade-Off: 

- Caching the dataframe speeds up aggregation times from minutes to seconds, but brings a memory utilisation trade-off. If the cached dataset exceeds available worker node RAM, Spark is forced to spill partitions to local disk.
- Moving data to local disk is always a performance bottleneck, even where local disk is SSD-based storage. 
- This is more likely to happen when the Spark cluster has been scaled horizontally with many small nodes with little memory, rather than with a smaller number of larger, better specified computers.

---
### Q3. Hotspots Through Time and Space
Question: Which stations experience the highest traffic density, and how do these primary hotspots shift across morning/evening commutes versus weekend leisure periods?

The use of the Folium mapping is based on code I wrote for a project for No1 Welsh Wing, RAF Air Cadets.<br>
See: https://github.com/daemonchild/rafac-no1-welsh-sector-map/blob/main/python/no1_welsh_sector_map.ipynb

First, I select and persist a dataframe for this specific question from the main dataframe:

Defining various temporal slices from the data, and then applying these to the dataset.

This code creates two subsets of the data where journey start and journey end data are renamed to a normalised feature name, and then combined into a single dataset. This means that a 'hotspot' can be defined as a busy station, whether it is the start or end of a journey. 

The data is sliced into temporal features such as "Weekday Morning Commute".<br>
Then I take only the true hotspots by filtering for the top 10% of trip counts.

A Folium map object is created to plot the hotspots onto. Layers are added for each time slice.<br>
Then circles are added for each hotspot sized by the number of trips, and also coloured by time slice.<br>
The output is saved to an HTML file to provide an interactive map.

The following cell should show the map directly in the notebook if uncommented.<br>
There are sometimes issues with rendering folium maps, so saving to HTML is a more reliable approach.<br>
The interactive map has also been uploaded to my website here:<br>
http://datascience.daemonchild.com/year3/dat6003/maps/task2_q3_citibike_hotspots_map.html

These are screenshots of the map at various zoom levels, with differnet selections of time slice:

![Zoomed Out](images/task2_q3_hotspots_zoomed_0.png "Hotspots Zoomed Out")<p>
![Zoomed 1](images/task2_q3_hotspots_zoomed_1.png "Hotspots Zoom Level 1")<p>
![Zoomed 2](images/task2_q3_hotspots_zoomed_2.png "Hotspots Zoom Level 2")

#### Analysis (Including Tasks C and E)

**Findings from Q3**

Core Traffic Density Hubs:

- High volume activity is heavily concentrated across middle Manhattan, lower Manhattan and key places in Brooklyn and Long Island.
- Stations near major transport hubs like Grand Central Station, Penn Station, and Columbus Circle experience the very high traffic volumes. This shows that people switch from one transport type to another to enter or exit the city.

Temporal Shifts (Commute vs. Leisure):

- Both commute time slices (Morning/Evening) show hotspots form clusters around residential and commercial journey hubs. Morning traffic surges at neighborhood exit stations, while evening rush shifts volume to commercial departure stations.
- The Weekend Leisure slice shows traffic patterns that move away from corporate zones and cluster heavily around recreational area, such as the borders of Central Park, riversides, and waterfronts. For example, the station shown in the screenshot below is "7th Ave & Central Park South" which displays over 22,000 weekend trips:

![Central Park](images/task2_q3_hotspots_central_park.png "Central Park")<p>

Citi Bike can use this data to inform the following activities:

Rebalancing of the Fleet:
- The commute time slices show directional imbalance (morning inflows vs different levels of evening outflows). The Citi Bike operations team must schedule rebalancing via pick-up vans overnight to restock residential and clear commercial sites before the day begins again at 0700. 
- Precise hotspot data can be used to inform exactly where to pick up bikes from, and where to deposit them to. 
- This data can also be used to ensure that weekend requirements are met for tourists, by rebalancing bikes to key pick up loactions for leisure riders.

Recreational Fleet Resizing:
- Weekend leisure spikes around Central Park and waterfronts show that some docks stations will experience capacity overflows on weekends. CitiBike can expand parking zones beyond physical dock sites near high-density leisure zones during Saturday and Sunday afternoons. 
- If a rider can't find an actual free dock site, allow them to drop off near one - within, say 20-50 metres - provided that the environment is kept tidy.

Infrastructure Bottleneck Identification:
- Stations exceeding heavy volume thresholds (such as the 22k+ hotspot shown in the screenshot) represent single points of failure for dock availability. Identifying these exact coordinates allows engineering teams to prioritise physical dock expansions or deploy overflow solutions as discussed above.

**Task C**
> c) Evaluate performance implications of distributed operations and implement optimisation strategies involving partitioning, caching, column pruning, Parquet and/or broadcast joins.

In answering the question, I did not need to perform many wide transformation operations. The transformations used were mostly filter and withcolumn, which can be carried out in a narrow manner on individual worker nodes. There was one wide action, the unionByName to combine two subset dataframes.


Column Pruning:

- A number of columns were removed from the source dataset during data preprocessing steps as discussed previously. 
- Prior to executing any aggregations, columns not useful to answering the specific question were dropped. The subset dataframe used for this question contained only ten features. 
- Pruning columns early minimises the memory footprint of the dataset in the worker node JVM. This aims to prevent memory pressure and reduces the volume of data serialised across network during wide shuffle operations. 

Early Filtering of Irrelevant Time Slices:

- Filtering out the "Other" category prior to executing the wide bilateral union and spatial aggregation drastically reduced the shuffle payload across cluster workers. This removed all trips that did not fall into the specific time slices being studied.

Union Efficiency:

- The standardising of column names using aliases (station_name, lat, lng) during the separation of starts and ends into dataframes allowed the unionByName to be carried out efficiently in a single pass. The renaming (alias) function can be carried out as a narrow transform, whereas the unionByName is a wide action.


Dataset Caching (Persist):

- Because the subset dataset (df_q3) is queried multiple times to generate separate hourly, daily, and monthly aggregations, it was cached in cluster memory using `persist(StorageLevel.MEMORY_ONLY)`. 
- The reduced size of this pruned dataset allows for this to be kept in memory more easily.
- Without persistence, Spark's lazy evaluation and DAG lineage would re-read the CSV files and re-execute preceding preprocessing steps for every individual action. 
- Caching ensures subsequent aggregation queries read straight from RAM, improving processing time dramatically.
- The dataframe was also 'unpersisted' at the end of the analysis to free up memory for the next analysis question.

Pandas Interoperability:

- Executing the groupBy and mean calculations on the distributed PySpark cluster nodes before converting the results to a Pandas dataframe ensures that heavy memory and CPU loads are handled by the cluster workers rather than causing issues for the local driver node. 
- The resultant pandas dataframe is very small and can be pivoted or modified as required with little overhead.
- Furthermore, once the reduced dataset was exported to pandas, it was further shrunk to display only the top 10% of hotspot locations, by trip count. This allowed the plotting of the map to be handled efficiently, and for any computer reviewing the HTML version of the map to perform well.

**Task E**
> e) Critically discuss findings, limitations, scalability and performance trade-offs.

Distributed Scalability Trade-Offs

Wide Transformations: 

- As for the previous question, the main performance challenge in Q3 lies in the wide action of unionByName between two dataframes.
- Grouping by several attributes forces Spark to execute a shuffle, which means moving data across the network so all rows sharing the same key end up on the same worker node. 
- As this dataset volume includes tens of millions of rides, the network I/O during this shuffle phase is likely to be the greatest bottleneck, although the serialisation and deserialisation of the data at each endpoint node also requires CPU activity.

Memory vs. Recomputation Trade-Off: 

- Caching the dataframe speeds up aggregation times from minutes to seconds, but brings a memory utilisation trade-off. If the cached dataset exceeds available worker node RAM, Spark is forced to spill partitions to local disk.
- Moving data to local disk is always a performance bottleneck, even where local disk is SSD-based storage. 
- This is more likely to happen when the Spark cluster has been scaled horizontally with many small nodes with little memory, rather than with a smaller number of larger, better specified computers.

Capacity Distortion:
- It is believed that trip counts measure successful docking, but do not capture users who wanted to dock or rent a bike at a hotspot but found docks completely full or empty. Integrating dock status logs from another dataset (not provided, but likely available to Citi Bike) would provide a more complete picture of capacity stresses.

---
### Q4. Duration Anomalies and Asset Vulnerability Risk
<font color="#ED6A24">Question: Can statistical outliers in trip duration, combined with station patterns, isolate potential asset loss, abandonment, or vandalism risks? What other potential benefits does Citi Bike receive from tracking late returns?</font>

This question uses the previously saved version of the dataset which includes the extreme outliers based on trip duration.<br>
The dataframe includes the duration anomalies where the trip is longer than 24 hours, which will be needed as a proxy for a "lost bike".

Conversely, it is missing the haversine distance calculations (length_metres), but these are not needed for this analysis, and can easily be added if they were required.

First, column pruning is carried out to take only the required fields forwards:

#### Distribution of Trip Duration

First, I will draw a binned view of the distribution. The bins are defined within Spark.<br>
Then "when" comparisons stop at the first condition that is matched.

Plot the count columns on a graph:

#### Exploring Additional Revenue for Late Returns

Prices for using Citibike are as follows:

|Feature| Single Ride | Day Pass | Citi Bike | Lyft Pink All Access |
|---|---|---|---|---|
|Bike Unlocks|$4.99|Free|Free|Free|
|eBike Price|$0.41/min|$0.41/min|$0.27/min|$0.27/min|
|Max Ride Times|30 mins|30 mins|45 mins|45 mins|

(NYC Citi Bike, n.d.)

In the dataset, "Single Ride" and "Day Pass" users are Casual, whereas Member users denote "Citi Bike" or "Lyft" membership.<br>
According to this NYC government [article on Citi Bike rules](https://portal.311.nyc.gov/article/?kanumber=KA-02221) and bylaws:

**Day Passes**

>Each individual trip begins when a bike is unlocked and ends when the bike is securely returned at any Citi Bike station. <br>Each trip can last up to 30 minutes. If your trip lasts longer than **30 minutes**, you will be charged an overtime fee.<br>The timer resets whenever you dock a bike, so you can make an unlimited number of trips during an access period.<br>

**Annual Memberships**

> Each individual trip begins when a bike is unlocked and ends when the bike is securely returned at any Citi Bike station. <br>Each trip can last up to 45 minutes. If your trip lasts longer than **45 minutes**, you will be charged an overtime fee. <br>The timer resets whenever you dock a bike, so you can make an unlimited number of trips during an access period.

Furthermore, according to NYC 311 (n.d.):<br>
> There will be a $1,200 penalty for Citi Bikes that are lost.

The dataset can be used to work out additional revenue for Citibike for trips that run over the limits specified.<br>

The following function builds a series of extra columns:
- max_ride_length_mins: 30 or 45 based on membership type
- extra_rate: 0.27 or 0.41 based on membership type
- extra_mins: the maximum of (duration - the maximum) or 0. This avoids the value being negative, which would result in a -ve bill!
- extra_revenue: extras_mins * extra_rate
- lost bike status, and a fee accordingly

I ran into an issue where the 'greatest' function (maximum of two) requires a column or string, so this doesn't work:

`greatest(col("duration_min") - col("max_ride_length_mins"), 0)`

However, the lit function returns a 'literal column' from a value, so this is required:

`greatest(col("duration_min") - col("max_ride_length_mins"), lit(0))`

(per https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.functions.lit.html)

Citi Bike continues to bill extra time fees while a bike is missing until the ride is terminated by docking, or the bike is flagged as lost/stolen. According to their terms and conditions, while a bike is missing, "extra time fees may be charged if the open ride continues past the time covered in your membership or pass". (NYC Citi Bike, n.d.)

However, once a bike is flagged as lost or stolen, the timer is stopped. I have put this marker at 1440 minutes (24 hours).<br>
So a cap is applied to the number of 'extra minutes' attracting a fee. This avoids a situation where a massive bill is produced when ride is ended after five days in addition to a lost bike fee.

Extracting this out into a new dataframe whcih contains only the rows where extra_minutes > zero. <br>
This is a much smaller dataframe so should fit in memory comfortably.

Here is a sample of this extended dataset:

Which user type is worst at returning the bike within the allocated time limit, and which user type loses the most bikes?<br>
To answer these questions, I have grouped the data by member_casual and then calculated totals.<br>
As the numbers run into millions, I have produced a 'pretty format' version of the dataframe.

Display a nice table of this data using Pandas:

Let's show this relationship as pie charts, with percentages per user type:

To answer the second part of the question, the data is grouped based on station start name, meaning that I can find hotspots for the where bikes are most often lost or stolen from, and where extra fees are most often charged for late returns.

The following prepares this data for plotting on a chart. It is more efficient to process these 15 rows in pandas than to have done this to the whoel dataframe in Spark, and then then just taken a small number of rows.

The following charts show the highest latre return fee earning start stations across the network.

#### Focusing on Lost Bike Hot Spots

For the next phase of the question, I will focus on mapping out the hot spots for lost bikes.

Charting the top 15:

Next these stations can be plotted onto a map to display all locations that have lost a bike.<br>
The size of the circle shows the number of bikes that have been lost or stolen.

The following cell should show the map directly in the notebook if uncommented.<br>
There are sometimes issues with rendering folium maps, so saving to HTML is a more reliable approach.<br>
The interactive map has also been uploaded to my website here:<br>
http://datascience.daemonchild.com/year3/dat6003/maps/task2_q4_lost_bike_hotspots_map.html

These are screenshots of the map at various zoom levels:

![Zoomed Out](images/task2_q4_lost_bikes_zoom_0.png "Hotspots Zoomed Out")<p>
![Zoomed 1](images/task2_q4_lost_bikes_zoom_1.png "Hotspots Zoom Level 1")<p>
![Zoomed 2](images/task2_q4_lost_bikes_zoom_2.png "Hotspots Zoom Level 2")

#### Analysis (including Tasks C and E)

**Findings from Q4**

Duration Outliers as Indicators of Abuse:
- The trip duration distribution charts show that while the majority of trips are completed well within the allocated time windows, and that most are under a qurter of an hour (19.48M), a significant tail of extreme outliers exists. This includes thousands of trips exceeding 3 hours, 12 hours, and even 24 hours.
- Trip durations that exceed the 24-hour threshold are classed as operational flags for bike loss, theft, or abandonment.

Geographic Concentration of Asset Risk:
- The top station rankings demonstrate that asset loss and late fees tend to be localised.
- "Soissons Landing" is top of the leader board for asset risk with four lost bikes attracting $4,800 in fees, followed closely by "Central Park North & Adam Clayton Powell Blvd", "5 Ave & E 87 St*, and "Huron St & Franklin St", with three lost bikes each.
- It is not clear from the data provided whether these fees were ever paid. 
- The number of lost or stolen bikes is very small given the number of trips undertaken in total, showing that the risk of running this business is low.

Extra-Time Fee Hotspots v Bike Loss:
- Stations generating the highest fees ("7 Ave & Central Park South" at $199k and "Central Park S & 6 Ave" at $196k) are driven primarily by the value for "extra-time minutes" rather than through lost bikes. 
- These locations likely represent tourist bottlenecks where riders continuously exceed the 30/45-minute limits without abandoning the bike.
- As discussed previously, this data can be used operationally to either engineer larger physical docking stations at these locations, or to provide means to allow virtual docking processes near these locations at peak times.

Beyond recovering replacement costs tracking late returns provides Citi Bike with operational metrics:

- In combination with dock station log datasets, monitoring long durations allows for flagging when docks are either over-busy or broken. 
- This also allows for predictive rebalancing of bikes accross the network, freeing up busy locations.
- Enforcing fees and immediate 24-hour lost bike replacement fees discourages theft or 'long-term borrowing' of public property.
- Accurate asset loss rates per station enables better risk modeling. This can lead to improved insurance premiums. 
- Engineers can target deployment improved physical lock mechanisms in high-loss zones, such as "Soissons Landing".

**Task C**
> c) Evaluate performance implications of distributed operations and implement optimisation strategies involving partitioning, caching, column pruning, Parquet and/or broadcast joins.

This question required the use of a number of wide transformations, such as groupBy operations. However, there were also efficiencies in the way that the data was handled:

Column Pruning:

- A number of columns were removed from the source dataset during data preprocessing steps as discussed previously. 
- Prior to executing any aggregations, columns not useful to answering the specific question were dropped. 
- Pruning columns early minimises the memory footprint of the dataset in the worker node JVM. This aims to prevent memory pressure and reduces the volume of data serialised across network during wide shuffle operations. 

Dataset Caching (Persist):

- Because the subset datasets (df_q4, and df_extra_fees) is queried multiple times they were cached in cluster memory using `persist(StorageLevel.MEMORY_ONLY)`. 
- The reduced size of this pruned dataset allows for this to be kept in memory more easily.
- Without persistence, Spark's lazy evaluation and DAG lineage would re-read the CSV files and re-execute preceding preprocessing steps for every individual action. 
- Caching ensures subsequent aggregation queries read straight from RAM, improving processing time dramatically.
- The dataframe was also 'unpersisted' at the end of the analysis to free up memory for the next analysis question.

Filtering:

- There were several scenarios where further filtering was carried out to produce smaller datasets to work with, for example `df_lost_bikes = df_extra_fees.filter(col("lost_bike") == 1)`. This specific example resulted in a 260 row dataset which could be exported to Pandas for processing, plotting and mapping on the driver node. 
- It is more efficient to process tiny dataframes like this on a single computer where it can be kept wholly in memory without any need for network shuffle operations at all.

When / Otherwise:
- Spark works on columns of data rather than entire rows. As the when/otherwise structure operates on a single column, this can be processed efficiently without loading the entire row into memory.
- Once a row matches a specific when() condition, subsequent conditions are bypassed for that row. This fact was used efficiently in the code above by ordering the when conditions such that the predicted "most hit" condition would come first.


**Task E**
> e) Critically discuss findings, limitations, scalability and performance trade-offs.

Distributed Scalability Trade-Offs

Wide Transformations: 

- As for the previous question, the main performance challenge in Q4 lies in the wide action of groupBy aggregations.
- Grouping by several attributes forces Spark to execute a shuffle, which means moving data across the network so all rows sharing the same key end up on the same worker node. 
- As this dataset volume includes tens of millions of rides, the network I/O during this shuffle phase is likely to be the greatest bottleneck, although the serialisation and deserialisation of the data at each endpoint node also requires CPU activity.

Memory vs. Recomputation Trade-Off: 

- Caching the dataframe speeds up aggregation times from minutes to seconds, but brings a memory utilisation trade-off. If the cached dataset exceeds available worker node RAM, Spark is forced to spill partitions to local disk.
- Moving data to local disk is always a performance bottleneck, even where local disk is SSD-based storage. 
- This is more likely to happen when the Spark cluster has been scaled horizontally with many small nodes with little memory, rather than with a smaller number of larger, better specified computers.

---
### Q5. Commuter Routines vs. Recreational Exploration
<font color="#ED6A24"> Question: How do round-trip frequencies distinguish between routine commuter workflows (members) and tourist or recreational exploration (casual users)? </font>

This question will be achieved by examining station-to-station loops where start_station_id == end_station_id alongside the spatial spread of unique coordinates.<br>
By calculating the geographic bounding box for each category, it should be possibel to see whether casual riders make local loops while members perform point-to-point journeys.

First, column pruning is carried out to take only the required fields forwards:

#### Distribution of Trip Length

This is a graph drawn in task 1 to check the distribution of haversine distances. It is useful again here in this question.

![Distribution Trip Distances](images/task1_trip_distances_distribution.png "Distribution Trip Distances")<p>

#### Round Trips
Modelling round trips by looking at trips that start and end at the same station location:

Graphing this data shows how more round trips are made by casual users than members, but that this is not skewed massively in favour of casual riders as would intuitively be expected.

The following creates a smaller filtered dataframe containing only the round trip data:

#### Bounding Boxes

The following code uses a groupBy to split the data into user type, then calculates a bounding box for trips made by those users.<br>
This first run of the code uses the entire df_q5 subset of the data, which includes all trips.

The bounding boxes for both user types in both summaries are the same, meaning that in all cases, the most extreme spread of stations was used by at least one user.<br>
The average length being 0 is expected for round_trips as there is no recorded feature for actual distance travelled by the bike; the only available metric is the calculated haversine distance.

#### Round Trip by Percentile

Another more meaningful summary can be made by splitting the data based on the percentile of the duration.

#### Plotting HotSpots for Round Trips on a Map

The following map shows the hotspots for round trips.

The following cell should show the map directly in the notebook if uncommented.<br>
There are sometimes issues with rendering folium maps, so saving to HTML is a more reliable approach.<br>
The interactive map has also been uploaded to my website here:<br>
http://datascience.daemonchild.com/year3/dat6003/maps/task2_q5_round_trip_hotspots_map.html

These are screenshots of the map at various zoom levels:

![Zoomed Out](images/task2_q5_round_trip_maps_zoom_0.png "Round Trips Zoomed Out")<p>
![Zoomed 1](images/task2_q5_round_trip_maps_zoom_1.png "Round Trips Level 1")<p>
![Zoomed 2](images/task2_q5_round_trip_maps_zoom_2.png "Round Trips Level 2")

#### Analysis (including Tasks C and E)

**Findings from Q5**

While both user types undertake round trips, where the start station and then end station are the same, there are some important differences.

Behavioral Differences by User Type:
- When looking at individual rider behaviour relative to the total trips taken, casual users took round trips approximately three times more often than members. This ratio confirms that casual riders treat the system differently by frequently returning bikes to their origin station.
- While casual users have a higher individual rate, the absolute volume of round trips splits at 42.1% casual versus 57.9% for members, reflecting the massive underlying dominance of annual subscribers in the Citi Bike dataset.
- Of course, many casual users will not make round-trips, while some members will; it is not a black and white split.
- While start-end station matching provides a reliable indicator of recreational loops, it cannot perfectly distinguish leisure riders from commuters forced to return to their origin due to a lack of open docks at their intended destination. However, this scenario would be rare, as it is unlikely that most people would ride all the way back; they would be more likely to return the bike to a nearby dock a few blocks away at most.

Duration of Round Trips:
- The round trip duration box plot shows a stark contrast. Round trips by casual users feature a substantially higher median duration, which capturs extended sightseeing, tourist and recreational rides.
- Conversely, member round trips have a much lower median of around 11 minutes. When annual subscribers perform a round trip, it likely reflects a brief errand such as a delivery rather than a leisure ride.

Recreational Hotspots:
- The mapping of round trip hotspots demonstrates that round trips by casual users are concentrated around major park perimeters and tourist zones, notably "Central Park S & 6 Ave", which alone logs over nine thousand casual round trips.
- Members use the bike network as a point-to-point transport tool (getting from home to the subway or heading to the office), whereas casual users make more round trips for leisure and exploration.

**Task C**
> c) Evaluate performance implications of distributed operations and implement optimisation strategies involving partitioning, caching, column pruning, Parquet and/or broadcast joins.

This question required the use of a number of wide transformations, such as groupBy operations. However, there were also efficiencies in the way that the data was handled:

Column Pruning:

- A number of columns were removed from the source dataset during data preprocessing steps as discussed previously. 
- Prior to executing any aggregations, columns not useful to answering the specific question were dropped. 
- Pruning columns early minimises the memory footprint of the dataset in the worker node JVM. This aims to prevent memory pressure and reduces the volume of data serialised across network during wide shuffle operations. 

Dataset Caching (Persist):

- Because the subset datasets (df_q5, and df_round_trips_only) are queried multiple times, they were cached in cluster memory using `persist(StorageLevel.MEMORY_ONLY)`. 
- The reduced size of this pruned dataset allows for this to be kept in memory more easily.
- Without persistence, Spark's lazy evaluation and DAG lineage would re-read the CSV files and re-execute preceding preprocessing steps for every individual action. 
- Caching ensures subsequent aggregation queries read straight from RAM, improving processing time dramatically.
- The dataframe was also 'unpersisted' at the end of the analysis to free up memory for the next analysis question.

Filtering:

- There were several scenarios where further filtering was carried out to produce smaller datasets to work with, for example where `start_station_name == end_station_name`. This specific example resulted in much smaller dataset of just under 600,000 rows. 
- Further aggregation and filtering resulted in summaries which could be exported to Pandas for processing, plotting and mapping on the driver node. 
- It is more efficient to process tiny dataframes like this on a single computer where it can be kept wholly in memory without any need for network shuffle operations at all.

When / Otherwise:
- Spark works on columns of data rather than entire rows. As the when/otherwise structure operates on a single column, this can be processed efficiently without loading the entire row into memory.
- Once a row matches a specific when() condition, subsequent conditions are bypassed for that row. This fact was used efficiently in the code above by ordering the when conditions such that the predicted "most hit" condition would come first.


**Task E**
> e) Critically discuss findings, limitations, scalability and performance trade-offs.

Distributed Scalability Trade-Offs

Broadcast Variables (applies to all Questions):

- None of the questions posed have offered the opportunity to utilise broadcast variables. This would be useful where something like a lookup table were being introduced.
- An example of how this could be used with this dataset is to create a smaller mapping table from the "station_name" fields and the "station_id" fields. The station names could then be dropped from the dataframe, and station_id's be looked up against this table. This concept could be extended further to include the latitude and longitude data in the lookup table.
- I did not do this because I have sufficient RAM in my cluster nodes to handle the entire dataset as it is. However, were I short of memory this might be a useful trade-off to make. While each broadcast data structure would use RAM on each worker node, this would arguably be siugnificantly less than storing the station_name, and lat/long coordinates with every row.
- The trade off would be that a look-up against this 'station data' table would have to be carried out regularly.

Wide Transformations: 

- As for the previous question, the main performance challenge in Q4 lies in the wide action of groupBy aggregations.
- Grouping by several attributes forces Spark to execute a shuffle, which means moving data across the network so all rows sharing the same key end up on the same worker node. 
- As this dataset volume includes tens of millions of rides, the network I/O during this shuffle phase is likely to be the greatest bottleneck, although the serialisation and deserialisation of the data at each endpoint node also requires CPU activity.

Memory vs. Recomputation Trade-Off: 

- Caching the dataframe speeds up aggregation times from minutes to seconds, but brings a memory utilisation trade-off. If the cached dataset exceeds available worker node RAM, Spark is forced to spill partitions to local disk.
- Moving data to local disk is always a performance bottleneck, even where local disk is SSD-based storage. 
- This is more likely to happen when the Spark cluster has been scaled horizontally with many small nodes with little memory, rather than with a smaller number of larger, better specified computers.

---
# Task 3: Distributed Clustering
(30%, ~960 words equivalent)

## Task 3a - VectorAssembler

> a) Transform DataFrames/RDDs into feature vectors using VectorAssembler and appropriate feature scaling.

To perform Machine Learning modelling operations against this dataset using Spark, it is necessary to create a vectorised column to use as input.<br>
Unlike libraries such as scikit-learn which automatically manage and stack columns internally, Spark’s distributed architecture requires explicit vectorisation via VectorAssembler. 

Spark SQL DataFrames are distributed collections of rows, where columns are treated as individual entities; they may not even be loaded into memory until required for an operation. To perform tasks across distributed worker nodes, Spark ML algorithms expect features to be encapsulated within a single VectorUDT column. This allows Spark to efficiently serialise, and transmit consistent datastructures between nodes during the iterative training loops without incurring heavy performance overheads. (Apache 2026)

Note: The next section is to explain the process I will be following using a small demonstration dataframe.

The treatment of numerical features is straightforwards. These can be simply combined into a column as shown here:

The above is indicative of what the Vector Assembler is doing, but transformations such as scaling, normalisation and other operations must also be carried out at this stage. 

> There is a little bit more work involved when we have categorical variable in the data. First step here, is to change categories to number, which is accomplished by using StringIndexer available in pyspark.ml.feature. The StringIndexer assigns unique values to each of the categories of a variable.<br>
(Shrestha 2021)

Here I am using the StringIndexer to convert the Rideable Type into a numerical index.<br>

The StringIndexer learns from the dataset by investigating the count of each category.<br>
This is then used to assign an index, starting at 0.0 for the most prevalent category (most common value), then 1.0 for the next prevalent and so on.

For example, for rideable_type, electic bikes are more prevalent than classic bikes:

|Category|Prevalence|Index|
|---|---|---|
|eBike|Most Common|0|
|Classic Bike|Second|1|

Then OneHotEncoder is then used to minimise the influence and bias of more prevalent categories by creating a sparse vector for each index.

|Category|One Hot Vector|
|---|---|
|eBike|(1,[0],[1.0])|
|Classic Bike|(1,[],[])|

The vector is make up of three parts:

1 - The length of the vector (n-1)<br>
2 - At which position is there a 1<br>
3 - The value that is being used as the encoder 

Because there are two categories, the second vector is made up of empty values.<br>
The final vector is *always* made this way.

This can then be OneHotEncoded to form a vector column.<br>
OneHotEcnoder creates dummy variables for each category; these categories are represented by two columns (vectors).

Finally, the features column can be normalised using a StandardScaler. This step is critical because the dataset contains mixed feature scales, ranging from spatial coordinates (latitude and longitude), trip durations spanning several minutes, to binary values from one-hot encoding. 

Without normalisation, features with larger numeric magnitudes or wider variances would disproportionately dominate the Euclidean distance calculations, skewing the cluster centroids.

### Feature Selection
Having experimented with the process with a small dataset, this can be applied to the Citi Bike dataset as a whole.

As KMeans clustering relies on Euclidean distance calculations to group data points, every feature selected must be numeric, continuous, and properly normalised. <br>
Choosing appropriate features to include in the vector column is vital and depends on the question being asked of the clustering algorithm.

The following is a general discussion of the features in this dataset with respect to their treatment for clustering purposes.

- Some of the features in the dataset provide no valuable information - such as the ride_id.
- Extreme outliers in terms of trip duration have already been removed during dataset preprocessing (>24 hours).
- Others are derived from other features, and therefore would simply introduce duplication and additional unwanted bias - for example, month_start and month_start_name etc.
- Columns like start_station_name or end_station_name are categorical variables. Calculating the "distance" between two stations numerically makes no sense unless mapped to coordinates, which are already provided via latitude and longitude features.
- Timestamps are represented as Unix epoch time values. This means that trips taking place at 0900 on two different days will have a massive numerical distance between them. Therefore, derived features such as hour_start are far superior for clustering than the timestamps.
- Distance metrics act as useful numerical features for predicting late-fee probabilities and clustering stations by typical trip radius.
- All this data is in 2026, so year is immaterial.

The features that *could* be included are as follows, however these will be reduced further to answer specific clustering questions:

|Feature|Type|
|---|---|
|rideable_type|Categorical|
|start_lat|Continuous|
|start_lng|Continuous|
|end_lat|Continuous|
|end_lng|Continuous|
|member_casual|Categorical|
|duration_min|Continuous|
|length_metres|Continous|
|hour_start|Continuous, Cyclical|
|hour_end|Continuous, Cyclical|
|day_of_week_start|Continuous, Cyclical|
|day_of_week_end|Continuous, Cyclical|
|month_start|Continuous, Cyclical|
|month_end|Continuous, Cyclical|

For cyclical features, additional encoding will be required as a sine/consine encoded value pair.<br> 
This will, for example, bring hours 0 and 23 closer together as they are in reality.<br>
This function will be used later to encode these features.

For features where the range is huge - such a duration and length - this function will be used to stop these features becoming dominant in the clustering calculations.

There is duplication in hour_start and hour_end in MOST cases, same with month and day of week.

The dataset is reduced to a subset selection based on the features selected:

### Perform Encoding for All Features

Let's encode the categorical features first. 

Here I am applying cyclical encoding for hours, days and months, and using logp transforms on length_metres and duration_min:

Modifying the list of continuous features to include the newly modelled versions:

Here the Vector Assembler is used to combined all features into a single column:

In PySpark ML, the 'features' column is the only useful one. All the intermediate and component columns are completely ignored by the algorithm during training. However, keeping all these intermediate columns in a large dataset increases memory overhead, and can slow down execution due to wide lineage trees.

Therefore, I will remove these columns before continuing:

The clustering will be slow, so I will run a 10% sample in order to explore the best values for cluster number 'k', along with silhoutte and wcss scores.

## Task 3b

> b) Apply PySpark MLlib KMeans clustering to identify patterns in Citi Bike usage.

To answer this task, I have used all of the features encoded and vectorised above.

<font color='red'>WARNING!</font>
This process took <font color='cyan'>27 minutes</font> on a 14 core i7 with 96GB RAM allocated to the Spark JVM.<br>
The parquet files for the models and predictions take several gigbytes of disk space.

If the run does not take place, the notebook will attempt to load the best predictions from a Parquet format file.

### Run KMeans

Before starting the KMeans clustering, Spark is told to optimise the machine learning process by optimising the persist option to Memory Only, which will keep the deserialised objects in workder node RAM.

## Task 3d - Silhouette Score and Elbow Method Analysis
> d) Evaluate cluster quality using metrics such as silhouette score and investigate alternative values of k.

In order to use the metrics Accuracy, Recall and F-Score, there must be a pre-labelled dataset to compare predictions against.<br>
In this case, I do not have such a dataset, so it is not possible to utilise these mtrics and a corresponding confusion matrix.

The Silhouette Score measures how well-separated and cohesive clusters are in K-Means clustering.<br>

- Cohesion $(a_{i})$: The average distance from point i to all other points in the same cluster (lower is better).
- Separation $(b_{i})$: The average distance from point i to all points in the nearest neighboring cluster (higher is better).

The individual silhouette coefficient $s_{i}$ is calculated as:

$s_{i}=\frac{b_{i}-a_{i}}{\max (a_{i},b_{i})}$

The highest score will give the 'best' clustering.

(GeeksforGeeks [Silhouette] 2026)

The score was calculated during the KMeans run above as follows: `score = evaluator.evaluate(predictions)`<br>
The result was stored for each value of 'k' for plotting below.<br>
Drawing the graph of the silhouette metric shows the variance in the quality of the clustering for different values of k:

The line chart clearly shows a peak where k=4 with a score of approximately 0.295. After k=4, the silhouette score drops sharply.<br>
Overall silhouette values point to slightly overlapping clusters rather than widely separated, hard-edged groups.

### Elbow Method

The elbow method is another way to view where the k value has the most effect. When the WCSS (Within-Cluster Sum of Squares) scores are plotted against different k values, the point at which the graph stops dropping rapidly and levels out suddenly is "the elbow". (GeeksForGeeks [Elbow] 2026)

This curve starts around 3.8x10^7 at k=2 and drops steeply through k=3. It shows a noticeable bend around k=4, leveling off but continuing downwards.<br> This curve tends to concur with the choice of best_k=4 from the silhouette scores above.

## Task 3c - Analysis Across Different Dimensions
> c) Perform clustering across at least two dimensions, for example:
> - Station Profiles: demand, arrivals/departures, temporal usage and user type;
> - Trip Behaviour: duration, estimated distance, time, rideable type and user characteristics.

In this section, I will analyse the output of the KMeans ML exercise above and review the clusters in several dimensions.

### Plotting the Clusters

Using the best_predictions dataframe, a number of plots can be created to show the clusters.<br>
The data is sampled to 10% of the size. Best predictions is around 2.7 million rows, so the sample size being used below is around 270,000 rows.<br>
This can easily be handled on one computer by Pandas.

#### Geographic Plot

This scatter plot shows the clusters in terms of latitude and longitude. <br>
The shape of New York can be clearly seen here.<br>
The clusters are well defined and clearly correlate to regions of the city.<br>
Without knowing the significance of areas of New York, it will be challenging to interpret this graph!

This data would best be plotted onto an interactive map.

The following cell should show the map directly in the notebook if uncommented.<br>
There are sometimes issues with rendering folium maps, so saving to HTML is a more reliable approach.<br>
The interactive map has also been uploaded to my website here:<br>
http://datascience.daemonchild.com/year3/dat6003/maps/task3c_kmeans_clusters_map.html

These are screenshots of the map at various zoom levels:

![Zoomed Out](images/task3c_kmeans_clusters_map_all_features_zoom_0.png "Clusters Zoomed Out")<p>
![Zoomed 1](images/task3c_kmeans_clusters_map_all_features_zoom_1.png "Clusters Level 1")<p>

#### Duration vs Length

Thsi plot shows the clusters when the data is filtered to duration < 60 min and length < 5km:

Duration and Length together represent speed of the bike during the journey.


There is a vertical line where Length = 0. These 'trips' correspond to trips where bikes were taken on a round trip. The haversine distance is zero even though the trip took some time.

Cluster 3 (Teal): 
- This cluster makes up the dense lower slice. It therefore captures fast, direct rides. This is likely corresponding with commutes or delivery runs made by seasoned members of the scheme.
- The sharp lower diagonal boundary represents the physical limits of cycling speed. It is not possible to travel a given distance any more quickly than is shown by this line.
- Rides along this bottom edge are moving at maximum direct speed. Some may even be rebalancing trips made in the back of a van.

Clusters 0, 1, and 2: 
- These clusters each spread upward into higher durations for the same distances. These are likely to represent recreational rides, scenic detours, or trips with stops.  

#### Duration vs Hour of Start

This plot shows a band of shorter trips runs across all hours for the day, while extended-duration outliers appear across multiple hours rather than belonging to a single 'anomaly cluster'. 

- Cluster 3 (Teal): dominates the lower-duration trips due to its large share.
- Cluster 2 (Orange): more prevalent during the hours of daylight.
- Cluster 0 (Dark Blue): is more visible among moderate and high-duration rides.   
- Cluster 1 (Light Blue) also more visible among moderate and high-duration rides.   

### PCA - Principal Component Analysis

For the above analysis, I manually chose likely variables and plotted these against one another.<br>
Domain knowledge is required to make the best guesses about which features will best explain the clusters.

Principal Component Analysis (PCA) is a feature reduction algorithm, that is useful when working with data that has many different features; it is impossible to draw a flat graph of complex multi-featured data.<br>
PCA looks at all those variables, finds the main features where the data varies the most, and squashes everything down into two principal components.<br>

It computes a linear combination of the original features, where PCs are ranked in order to find those which have the greatest varience.<br>
The first PC and second PC should be completely uncorrelated.

Save out the PCA dataframe:

Note - this takes around 11-12 minutes is set to True.

Persist the dataset

#### Replotting the Silhouette and Elbow Charts post PCA

#### Plotting PCA1 and PCA2

The PCA scatter plot shows well-defined, diagonal "ribbon-blob" structures.<br>
While there is some overlap at the boundaries, the cluster show clear separation as they vary across Principal Components 1 and 2.<br>


#### Mapping PCs to Original Features

The next phase is to map the PCs back to the original features that went into the KMeans clustering exercise.<br>
To do this, it is necessary to go back to the df_task3 which used to feed the VectorAssembler (before feature columns were pruned for efficiency).<br>
I asked Gemini AI to assist (see log), and have used some of the code produced here.

Expanding the feature names from the order that columns went into the Vector Assembler:

Create a weighted table that shows how each feature contributes to each PC feature:

### PCA and Cluster Analysis 

The tables produced above can be used to help analyse the cluster make up.

**Weighted Table:**
|PC No.|Feature 1|Feature 2|Feature 3|Feature 4|
|---|---|---|---|---|
|PC1|end_lat: -0.463| start_lat: -0.463| end_lng: -0.442| start_lng: -0.439|
|PC2|member_casual_vec[0]: +0.554| member_casual_vec[1]: -0.554| duration_min_log: -0.292| rideable_type_vec[0]: -0.250|
|PC3|rideable_type_vec[0]: -0.574| rideable_type_vec[1]: +0.574| member_casual_vec[0]: -0.339| member_casual_vec[1]: +0.339|
|PC4|end_lng: -0.414| end_lat: +0.385| start_lng: -0.385| start_lat: +0.384|

In this table, the absolute value shows how strongly a feature influences that component, while the sign (+ve/-ve) shows direction and relationship.<br> 
This is not a case of "more vs. less" in isolation; all features must be takes together.

The sign of a weight indicates direction and relative contrast along a component axis. Features sharing the same sign on a component move together along that axis (such as start_lat, start_lng, end_lat, and end_lng all carrying negative weights on PC1 to represent shared spatial position), whereas features with opposite signs move in opposition and capture contrasts (such as member_casual_vec[0] versus member_casual_vec[1] on PC2, or latitude versus longitude on PC4). 

**What Each Principal Component Captures**

- **PC1 — Geographic Position** (`end_lat`, `start_lat`, `end_lng`, `start_lng` all ~`-0.44` to `-0.46`)<br>
Every coordinate has a similar weight and the same negative sign. That means start and end locations move together rather than pulling against each other, giving a general map-position axis across the CitiBike network.

- **PC2 — Rider Type & Trip Duration** (`member_casual_vec[0]` `+0.554` vs. `member_casual_vec[1]` `-0.554`, with `duration_min_log` `-0.292` and `rideable_type_vec[0]` `-0.250`)<br>
The rider-type indicators sit on opposite sides (+ and -), working alongside trip duration (duration_min_log) and bike type (rideable_type_vec[0]). This separates quick, routine trips from longer or differently structured rides.

- **PC3 — Bike Type & Rider Contrast** (`rideable_type_vec[0]` `-0.574` vs. `rideable_type_vec[1]` `+0.574`, alongside `member_casual_vec[0]` `-0.339` and `member_casual_vec[1]` `+0.339`)<br>
Opposite signs on the bike type indicators backed up by smaller opposing weights on the rider indicators, highlight differences in bike choice (such as electric vs. classic bikes) and how different rider groups use them. 

- **PC4 — Latitude vs. Longitude** (`end_lng` `-0.414`, `end_lat` `+0.385`, `start_lng` `-0.385`, `start_lat` `+0.384`)<br>
While PC1 sees all four coordinates working together, PC4 sets latitude (+) against longitude (-) for both start and end points. It captures how trips shift north or south compared with east or west.

**Mapping PCs to Clusters**

**Cluster Summary Table**
|Cluster|Share|Duration (mean)|Distance (mean)|Rider Mix|Bike Mix|Spatial & Timing Notes|
|---|---|---|---|---|---|---|
|0|21.96% (593,696)|11.55 min|1,741.40 m|99.2% member|99.9% classic|~40.73°N, -73.98°W; shortest average distance; ~13.9h, day ~4.0, month ~5.7|
|1|12.68% (342,766)|11.30 min|2,146.98 m|89.6% member, 10.4% casual|89.8% electric, 10.2% classic|~40.79°N, -73.93°W; notably further north & east; ~14.1h, day ~4.0, month ~5.9|
|2|17.37% (469,606)|19.63 min|2,578.52 m|100.0% casual|75.6% electric, 24.4% classic|~40.73°N, -73.97°W; longest duration & distance; ~14.5h, day ~4.2, month ~6.0|
|3|47.99% (1,297,505)|11.86 min|2,562.02 m|100.0% member|100.0% electric|~40.73°N, -73.98°W; largest share, brisk ~11.9 min for ~2.56 km; ~14.1h, day ~4.1, month ~5.7|


- Cluster 0: Member trips on classic bikes, shortest distance. Reflects the PC2/PC3 split. Almost purely members on classic bikes, with shorter distances (1,741.40 m). The rides are sitting in the main ~40.73°N, -73.98°W zone (from PC1).

- Cluster 1: Northern/Eastern trips on electric bikes. Influenced mainly by PC1 and PC4 because its coordinates shift further north and east (~40.79°N, -73.93°W), paired with mostly electric bikes.

- Cluster 2: Casual longer-duration rides. This is influenced mainly by PC2, with 100% casual riders and much longer, more leisurely trips than the other clusters. (19.63 min mean, 2,578.52 metres mean)

- Cluster 3: High-volume electric member trips. Captures nearly half of all trips (47.99%), and combines 100% member and 100% electric-bike usage. These are medium-long distances at decent speeds (2,562.02 m in 11.86 min), reflecting the core PC2/PC3 trips. 

These cluster formations are supported by the analysis from EDA questions answered in Task 2 previously, and can be clearly seen on these charts:



The following plot of PCA1 vs Duration checks real-world behaviour against a component axis. As stated above, PC1 captures spatial position (start_lat, start_lng, end_lat, end_lng), so plotting trip duration against PC1 shows whether longer rides, like Cluster 2's ~19.6 min average, cluster in particular zones of the city, or spread across the whole map.

## Task 3e - Critical Assessment
> e) Interpret cluster characteristics and critically assess the strengths, limitations and computational trade-offs of distributed clustering.

(Clusters and their formation have been analysed above.)

### Strengths, Limitations and Computational Trade-offs

**Strengths:**
- KMeans clustering in Spark version > 3.x defaults to the KMeans|| version, which has the advantage of being architected to work in a parallel manner on distributed worker nodes.
- One of the biggest strengths of distributed computing is the ability to process massive datasets. Using Scikit-Learn on a single computer might manage some large datasets, but also might crash when memory limits are exceeded. Spark ML’s distributed K-Means algorithm processed millions of records across cluster worker nodes in parallel without overloading the driver.
- The clustering algorithm successfully broke the trip data into segments, and detected differences in behaviour such as routine commuters vs casual explorers. It managed this without requiring supervised learning, such as labelling the data.
- A great strength of using PySpark for working with Big Data is that a Python programmer can produce good results without needing to learn the Scala language. While it is necessary to understand how Spark works to maximise efficiency, getting basic results does not require much additional knowledge. In particular, the DataFrame data structure abstracts a lot of the complexity away from the programmer.
- The optimisation engines built into Spark (Catalyst and Tungsten) allow for behind the scenes efficiencies, and optimise the loading and processing of data. Again, the programmer does not need to know or understand exactly how this works. It just does.

**Limitations:**

Wide Transformations: 

- The main performance challenge lies in wide transformations such as groupBy aggregations, or joins.
- Grouping by several attributes forces Spark to execute a shuffle, which means moving data across the network so all rows sharing the same key end up on the same worker node. 
- As this dataset volume includes tens of millions of rides, the network I/O during this shuffle phase is likely to be the greatest bottleneck, although the serialisation and deserialisation of the data at each endpoint node also requires CPU activity.
- Machine Learning operations like KMeans Clustering require a large number of shuffle operations. Distance calculations to cluster centroids require sending centroid coordinates and aggregating vector sums across all partitions and workers.

**Computational Trade-Offs**

Memory vs. Recomputation Trade-Off: 

- For Machine earning, heavy data shuffling can occur if data partitions are unbalanced or if the Features vector column isn't cached properly in memory using `persist()` prior to running many, many iterative clustering loops.
- Caching the dataframe speeds up aggregation times from minutes to seconds, but brings a memory utilisation trade-off. If the cached dataset exceeds available worker node RAM, Spark is forced to spill partitions to local disk.
- Moving data to local disk is always a performance bottleneck, even where local disk is SSD-based storage. 
- This is more likely to happen when the Spark cluster has been scaled horizontally with many small nodes with little memory, rather than with a smaller number of larger, better specified computers.

---
# Reproducibility and GenAI Requirements

## Generative AI Statement

Beyond the use of Gen AI as described below, this report is my own work.

A chronological prompt log of AI prompts is provided so that all tasks including Spark cluster engineering, data preparation, feature engineering, and clustering phases oif the project remain auditable and repeatable. As there was a lot of work to be carried out this term, I started this project immediately and worked through it quite quickly. This meant that I needed to return to complete sections and/or rework them slightly as the term progressed, and workshop classes revealed more techniques or knowledge. This means that log entries will not strictly follow the order of tasks in the assessment brief.

GenAI was used throughout the project including Spark cluster development, including building containers, data exploration, and troubleshooting. I use AI in my daily work, and am used to using it as an "extended Google search". I try not to let AI lead my thinking, but rather use it as a tool to speed up development to where I am trying to reach. 

Using GenAI on a university project such as this one has some technical risks that require human attention to mitigate:

- Hallucination and incorrect code: Suggested libraries, APIs, parameter names, or transformations can be subtly wrong. All generated snippets were verified against the actual DataFrame schema, Spark execution behaviour, and expected outputs. In a Jupyter notebook, it is fairly easy to run AI provided code and work out whether it is helpful or not. I nearly always make changes to the provided code for functionality, readabilty, or add additional comments.

- Cyber Security: Although local CSV files and notebooks carry lower trusts risks, pasting code snippets still requires inspection so malicious or dangerous code is not unknowingly run on my computer, or that of my project assessor. Furthermore, it is important to review what is written, pasted or shared *into* AI prompts carefully to ensure that no proprietary or sensitive information is shared. Such material might include API keys, passwords, contact details.

- Automation bias: Plausible explanations or neat code can encourage over-trusting results; every step was cross-checked. All summary statistics, and visual outputs suchas graphs and maps were checked to ensure that results seem plausible within the context of the dataset being analysed. 

## Design Decisions

Design decisions were not specifically logged separately, but are evident in notes and dicussions throughout the notebook above.<br>
Here is as summary of the key decisions: 

- Multi-environment execution support: The notebook was designed to run across three Spark cluster modes (`local`, `simulation`, and `physical`). Each type needs separate configuration for Spark master URLs, driver/worker IPs, Python paths, and dataset directories.

- Dynamic memory and partition sizing: Worker/driver memory (`WORKER_NODE_MEMORY`), off-heap memory (`WORKER_MEM / 8`), and shuffle partitions (`WORKER_MEM * 4`) are calculated programmatically from a single memory parameter.The `lz4` compression algorithm is enabled for shuffle compression. This was an attempt at automatically tuning performance based on the user provided figure to match their own local workstation memory.

- Containerised & physical cluster architecture: For simulated and physical cluster operation, it was decided to utilise Docker to simplify the cluster build, especially dependency management. A Jupyter Server was used for the Spark Driver, and offical Apache Spark images for the Master and Worker nodes. After much troubleshooting to match Python versions across default containers, custom Jupyter-Spark images were created to support both Spark 3.5.0 and 4.2.0. The physical cluster was built using an Alpine Linux base install + Docker on several old PCs acting as nodes - three workers plus a combined master/driver node. (Container Specs are provided in the public [GitHub Repository for this project](https://github.com/daemonchild/cardiffmet-dat6003-big-data-and-distributed-computing/tree/main/assessment/containers) and on my [Docker Hub](https://hub.docker.com/repository/docker/daemonchild/jupyter-spark/general) page.)

- Configurable download and debug flags: `FORCE_CSV_DOWNLOAD` (default: `False`) and `GLOBAL_DEBUG` allow the user of the notebook to control data downloads and logging verbosity without altering the rest of the notebook. It allows a user to "Run All Cells" and sit back and wait!

- Modular utility library (`utils`): In the first and second years of my degree, I wrote a number of useful functions and found that I was including them in every Jupyter notebook project. These include display, Internet access checks, time/date, graphing, and file functions. In this terms assessments, I have put these utilities into an external module to keep notebook code focused on analysis. (The project assessor can review the [utils module code](https://github.com/daemonchild/cardiffmet-dat6003-big-data-and-distributed-computing/tree/main/assessment/notebooks/utils) directly from the public project GitHub repository.)

- Switchable screen vs. print graph palettes: Two distinct colour palettes and colourmaps are provided, and can be switched by the user of the notebook using a simple FLAG. Options are: `screen` which uses Citi Bike brand colours from their website on a dark-background colours, and `paper` using a light 'professional' scheme and white background to save ink for printing.

- Deliberate use of intermediate `.count()` or `show()` calls in preprocessing: Preprocessing was split into separate cells with `.count()` actions after each step to show row-by-row impacts for transparency/exploration. It is recognised that this breaks the principle of lazy evaluation and building up a DAG of transformations before a single 'go do it' action in a preprocessing pipeline that would be intended for production. However, the descision was made to run the notebook in this way to explicitly explore what impact each stage had on the dataframe contents. Similarly, other pipeline steps were also broken in this way during the entire notebook, including the Kmeans clustering section, again for transparency rather than efficiency. Persisting dataframes offset these performance impacts to some degree during the EDA phase.

- Filtering of Null values, and anomaly preservation: During preprocessing, null values were filtered only on critical start attributes (`start_lat`, `start_lng`, `start_station_id`, `started_at`) while records with missing end fields were retained. These missing values may indicate lost, stolen, or unreturned bikes. A separate `df_citibike_for_anomalies` dataframe that contained all anomalies was carved off and retained for a specific question in Task 2; the rest of the notebook worked with the filtered dataset.

- Geospatial and time-bound filtering: Coordinates were validated against a five-borough NYC bounding box (siphoning out-of-bounds rows into `df_out_of_bounds`). Thre were no trips removed as the bounding box was generous. Trip start dates were checked against `2026-03-01` to `2026-08-31`, while preserving trips crossing midnight at the end of August. 

- Distance calculations Haversine distances (`length_metres`) were computed using native PySpark maths functions (`haversine_distance_pyspark`) rather than NumPy. As the distances are relatively short, and I was interested in 'as the crow flies' trip lengths, a straight euclidian distance could have been used instead of the Haversine distance. The difference in time to calculate did not matter as this is a batch analysis rather than a streaming process.

- Column pruning: Identifier columns (`ride_id`, `start_station_id`, `end_station_id`) are dropped to reduce memory and shuffle overhead. These columns add no analytical value outside of operational processes. A decision to drop the station IDs and keep the station Name columns was made to avoid needing to perform a secondary lookup of station IDs against names for maps and graphs. This could have been facilitated by a smaller data dictionary propogated as a broadcast variable. However, as the station name was in the dataset already, it was simply kept.


## Evidence Logs
The log of AI usage, and accompanying git commit log are provided in this repository as markdown files.<br>
It will be included in my academic submission as a PDF.<br>
NB: Logs were programatically created from Google Gemini chat log HTML *which does not include dates*.<br>
Dates in the logfile are therefore approximate, having been worked out from Git Commits.<br>

- [AI Usage Log](https://github.com/daemonchild/cardiffmet-dat6003-big-data-and-distributed-computing/tree/main/assessment/ai_usage_log/ai_usage_log.md) 
- [Git Commit Log](https://github.com/daemonchild/cardiffmet-dat6003-big-data-and-distributed-computing/tree/main/assessment/git_log/git-log-dat6003.md)

GitHub repository: https://github.com/daemonchild/cardiffmet-dat6003-big-data-and-distributed-computing

Development was tracked through numerous Git commits. <br>
A single branch was used (main), and some merges were used to bring together content from two devices (a MacBook and a Linux workstation).<br>

### Gource Visualisation
I have created a visualisation of the project build from the Git logs, which can be seen here:

http://datascience.daemonchild.com/year3/dat6003/videos/gource.mp4

It was created using this command:

```
gource -1024x768 --seconds-per-day 0.7 --auto-skip-seconds 1 --stop-at-end --hide filenames,dirnames -o - | \ 
ffmpeg -y -r 60 -f image2pipe -vcodec ppm -i - -vcodec libx264 -preset medium -pix_fmt yuv420p -crf 20 -threads 0 git_log/gource.mp4
```

---
# References

Here is the list of papers, books and websites referred to in this project.<br>

- **Accredian Publication (n.d.)** *EDA with PySpark.* Medium. Available at: https://accredianpublication.medium.com/eda-with-pyspark-1f29b7d1618 (Accessed: 12 October 2026).
- **Apache Software Foundation (2026).** *Spark MLlib — Basic Statistics and Data Types. Apache Spark Documentation.* https://spark.apache.org/docs/latest/ml-guide.html (Accessed: 29 October 2026).
- **Domo (2024)** *Data Never Sleeps 12.0.* Available at: https://www.domo.com/learn/infographic/data-never-sleeps-12 (Accessed: 30 October 2026).
- **GeeksforGeeks (n.d.)** *Python Size of String in Memory.* Available at: https://www.geeksforgeeks.org/python/python-size-of-string-in-memory/ (Accessed: 12 October 2026).
- **GeeksforGeeks (2026)** *Elbow method for optimal value of k in KMeans.* Available at: https://www.geeksforgeeks.org/machine-learning/elbow-method-for-optimal-value-of-k-in-kmeans/ (Accessed: 23 November 2026).
- **GeeksforGeeks (2026)** *What is Silhouette Score.* Available at: https://www.geeksforgeeks.org/machine-learning/what-is-silhouette-score/ (Accessed: 27 October 2026).
- **GPS.gov (n.d.)** *GPS Accuracy.* Available at: https://archive.gps.gov/systems/gps/performance/accuracy/ (Accessed: 30 October 2026).
- **Karau, H., Polak, A. and Warren, R. (2026)** *High Performance Spark: Best Practices for Scaling and Optimizing Apache Spark*. 2nd edn. O'Reilly Media.
- **Katal, A., Wazid, M. and Goudar, R.H. (2013)** *Big Data issues and challenges.* Available at: https://www.stat.purdue.edu/~doerge/BIOINFORM.D/SPRING16/KatalWazidGoudar_2013.pdf, (Accessed: 29 October 2026).
- **Kettle, S. (2017)** *Distance on a sphere: The Haversine Formula.* ESRI Community, 5 October. Available at: https://community.esri.com/t5/coordinate-reference-systems-blog/distance-on-a-sphere-the-haversine-formula/ba-p/902128 (Accessed: 3 November 2026). 【1-d93672】
- **NYC 311 (n.d.)** *Bike Share Program (Citi Bike) Information.* Available at: https://portal.311.nyc.gov/article/?kanumber=KA-02221 (Accessed: 27 October 2026).
- **NYC Citi Bike (n.d.)** *Pricing, Citi Bike NYC.* Available at: https://citibikenyc.com/pricing (Accessed: 27 October 2026).
- **Pandas Development Team (n.d.)** *Scaling to large datasets.* Available at: https://pandas.pydata.org/pandas-docs/stable/user_guide/scale.html (Accessed: 12 October 2026).
- **Relia, K., Li, Z., Cook, S.H., Vannucci, M. and Gelman, A. (2018)** *Socio-spatial Self-organizing Maps: Using Social Media to Assess Relevant Geographies for Exposure to Social Processes. Proceedings of the ACM on Human-Computer Interaction, 2(CSCW)*, Article 145, pp. 1-22. Available at: https://pmc.ncbi.nlm.nih.gov/articles/PMC6448781/ (Accessed: 16 October 2026).
- **Shrestha, S. (2021)** *Preparing Data for Apache Spark ML Model. Medium, 11 November.* Available at: https://medium.com/@statistics.sudip/preparing-data-for-apache-spark-ml-model-4fedcc31a0f4 (Accessed: 27 October 2026).
- **Walks & Devour (2026)** *NYC by the numbers.* Available at: https://www.walksdevour.com/blog/nyc-by-the-numbers/ (Accessed: 3 November 2026).
- **Ward, J.S. and Barker, A. (2013)** *Undefined By Data: A Survey of Big Data Definitions.* Available at: https://www.adambarker.org/papers/bigdata_definition.pdf (Accessed: 29 October 2026).
---
