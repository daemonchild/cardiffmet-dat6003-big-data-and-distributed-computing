# cardiffmet-dat6003-big-data-and-distributed-computing

## Repository Folder Structure

```
|── README.md                                   <-- This file
├── assessment                                  <-- Main assessment folder
│   ├── ai_usage_log                                <-- AI usage log
│   ├── benchmark_results                           <-- Results for 750+ benchmark runs
│   ├── containers                                  <-- Docker container specifications
│   │   ├── daemonchild-jupyter-spark-3.5.0
│   │   └── daemonchild-jupyter-spark-4.2.0
│   ├── datasets                                    <-- Dataset folder
│   ├── git_log                                     <-- Git commit log
│   ├── notebooks                                   <-- Jupyter notebooks (Writ1)
│   │   ├── graphs                                      <-- Graph output
│   │   ├── images                                      <-- Images used in notebook
│   │   ├── maps                                        <-- Mapping output
│   │   └── utils                                       <-- Utils python library
│   └── style-sheets                                <-- CSS for converting Markdown to reports
│   └── writ1                                       <-- Writ1 Folder
│   └── writ2                                       <-- Writ2 Folder
├── scripts                                     <-- Helper Scripts
└── uni_documents                               <-- University assessment brief documents
```

# Writ 1 - Task/Assessment brief:
The aim of this assessment is to critically evaluate and implement distributed computing paradigms, applying advanced techniques to perform exploratory data analysis (EDA), clustering, and prediction modelling on the NYC Citi Bike Trip History dataset. 

You will explore challenges and trade-offs in distributed systems, including scalability, partitioning, shuffle operations, performance optimisation, data quality, privacy and governance. You are expected to incorporate relevant academic literature and critically reflect on the choice of tools, techniques and design decisions.

The dataset comprises Citi Bike trip records from March to August 2026, capturing large-scale urban mobility patterns across New York City. Key attributes include rideable type, start and end timestamps, start/end stations, geographic coordinates, and member/casual user type. 

The data is freely available from the official Citi Bike trip-data repository: https://s3.amazonaws.com/tripdata/index.html

## Task 1: Data Comprehension and Preparation 
(25%, ~800 words equivalent)

a)	Download all Citi Bike trip-history files for March–August 2026 and efficiently ingest them into a single distributed RDD or DataFrame using PySpark.

b)	Evaluate the dataset using the 5 Vs of Big Data (Volume, Velocity, Variety, Veracity and Value), considering the implications of its scale and characteristics for distributed processing.

c)	Preprocess the dataset by:

- removing unnecessary columns and duplicates;
- handling missing and inconsistent values;
- converting timestamps and deriving relevant temporal features;
- validating geographical and trip-duration data;
- normalising/scaling features and addressing outliers where appropriate.

d)	Document and justify data-preparation decisions, including their implications for subsequent EDA, clustering and prediction.

## Task 2: Exploratory Data Analysis (EDA) and Performance Optimisation 
(45%, ~1440 words equivalent)

a) Formulate at least five exploratory questions across temporal, spatial, trip and user dimensions. 

For example:
- How does ride volume vary by hour, day and month?
- How do member and casual riders differ in usage patterns?
- Which stations and station pairs have the highest demand?
- How do trip duration and rideable type vary spatially and temporally?

b) Use PySpark transformations and actions, including operations likely to trigger shuffles such as groupBy, joins, distinct and orderBy.

c) Evaluate performance implications of distributed operations and implement optimisation strategies involving partitioning, caching, column pruning, Parquet and/or broadcast joins.

d) Present findings using appropriate visualisations (Matplotlib/Seaborn, Tableau or equivalent).

e) Critically discuss findings, limitations, scalability and performance trade-offs.

## Task 3: Distributed Clustering
(30%, ~960 words equivalent)

a) Transform DataFrames/RDDs into feature vectors using VectorAssembler and appropriate feature scaling.

b) Apply PySpark MLlib KMeans clustering to identify patterns in Citi Bike usage.

c) Perform clustering across at least two dimensions, for example:
- Station Profiles: demand, arrivals/departures, temporal usage and user type;
- Trip Behaviour: duration, estimated distance, time, rideable type and user characteristics.

d) Evaluate cluster quality using metrics such as silhouette score and investigate alternative values of k.

e) Interpret cluster characteristics and critically assess the strengths, limitations and computational trade-offs of distributed clustering.

### Reproducibility and GenAI Requirements (assessed across Tasks 1–3)

Reproducibility, development practice and responsible GenAI use contribute to the marks awarded across all three tasks. 

You must maintain a meaningful Git commit history, provide a design-decision log, and submit a GenAI declaration and prompt log where GenAI tools have been used. 

These materials should demonstrate development, experimentation, debugging, verification and refinement. 

You should critically address risks including hallucination, incorrect code, data leakage, prompt injection, automation bias and loss of reproducibility. 

Approximately 300 words equivalent, inclusive within the overall 3,200-word limit, should be allocated to this reflective evidence.


Word count (or equivalent):	3200 words equivalent. This a reflection of the effort required for the assessment. 

*Word counts will normally include any text, tables, calculations, figures, subtitles and citations. Reference lists and contents of appendices are excluded from the word count. Contents of appendices are not usually considered when determining your final assessment grade.*


---


# Writ 2 - Task/Assessment brief:
Following completion of the WRIT1 project, prepare a critical review evaluating two or three significant issues organisations should consider when analysing big data using distributed systems. Select issues relevant to your experience with PySpark and the NYC Citi Bike dataset. These may relate to big-data challenges, governance, or distributed-system design, such as data quality, privacy, scalability, provenance, fault tolerance, data partitioning, or coordination.

For each selected issue, critically evaluate its significance, including relevant implications, trade-offs, limitations, and potential consequences for analytical performance, reliability, scalability, data trustworthiness, and responsible data use. Where appropriate, use your WRIT1 experience to demonstrate how these issues arise in practice and how they might be addressed.

Support your analysis with recent academic literature and authoritative professional or technical sources. The review should demonstrate critical evaluation, synthesis of evidence, and practical application, rather than a descriptive account of different issues. 

Word count (or equivalent): 800 words equivalent
