
<div class="report-title-citi">Big Data and Distributed Computing</div>
<div class="report-title-main">Citi Bike New York Data Project</div>
<div class="report-subtitle-orange">Assessment Reflective Report - Writ2</div>

  
|**Assessment Code:** |WRIT2|
|---|---|
|**Author:**|Tom Rowan, ST20285213|
|**Course:**|DAT6003_S1_26|
|**Course Tutor:**|Imtiaz Hussain Khan, PhD|

  
---

<h1 class="report-h1">Key Issues in Analysing Big Data Using Distributed Systems</h1>

<h2 class="report-h2">Introduction</h2>

Distributed data-processing frameworks such as Apache Spark have become essential for organisations that need to analyse large-scale datasets efficiently. The growth of urban mobility platforms, IoT systems, online services, and digital transactions has created data volumes that exceed the practical limits of traditional single-machine analytics. 

Spark addresses this challenge by providing distributed storage, parallel processing, fault tolerance, and machine learning capabilities. However, the use of distributed systems introduces significant technical and organisational challenges. 

This review evaluates three issues that organisations should consider when analysing big data using distributed systems: 

- Data Quality and Veracity
- Data Scalability
- Governance and Responsible use of Big Data

These issues are examined using experiences gained during analysis of approximately 27 million NYC Citi Bike records using PySpark. Exploratory data analytics and machine learning techniques were applied to identify travel patterns, rider behaviours and to point to advantages that can be gained for the Citi Bike organisation. This discussion critically evaluates the implications, trade-offs and risks associated with each and considers how organisations can mitigate them.

---

<h2 class="report-h2">Data Quality and Veracity</h2>

Data quality is arguably the most significant challenge in big-data analytics because the value of any analysis depends on the trustworthiness of the input data. This has long been an established understanding in Computer Science as Charles Babbage wrote about this in his 1864 autobiography:

>On two occasions I have been asked [by members of Parliament], "Pray, Mr. Babbage, if you put into the machine wrong figures, will the right answers come out?" I am not able rightly to apprehend the kind of confusion of ideas that could provoke such a question.
(Babbage 1864)

While distributed systems enable organisations to process huge datasets efficiently, this means that they can also amplify the errors in poor-quality data. Errors and omissions replicated across thousands of partitions can influence aggregations, machine learning models, and business decisions on a large scale.

The Citi Bike dataset demonstrated several common data quality issues, including missing station information, incomplete location records, duplicate ride identifiers, and anomalous trip durations. Although these issues represented under 1% of the dataset, when scaled against 27 million rows, this represents tens of thousands of records requiring further consideration. For example, in the initial exploration of the dataset, there were approximately 75,000 records with missing end-station ID information and several hundred duplicate ride identifiers. 

A key challenge for organisations is deciding whether problematic records should be removed, corrected, or retained unmodified.

Removing incomplete records improves data cleanliness and analytical reliability, and likely reduces memory and processing overheads as the data size is reduced. However, this can also lose operationally valuable information. During the Citi Bike project, a design decision was made to keep records with missing end-station information because they potentially indicated stolen, abandoned, or unreturned bicycles. This dataset was then used to investigate lost bike fees and asset risk.

There is therefore a trade-off between data cleanliness and preserving evidence of important real-world events. Despite what Mr Babbage suggests, *bad data is not always useless data*.

Machine learning applications further increase the importance of data quality. Clustering algorithms such as K-Means rely heavily on distance calculations, making them sensitive to outliers and invalid values. Such records can distort centroid placement and create poor clusters. Before any clustering could be carried out, preprocessing was required, including confirming the validity of dates and times, geospatial filtering, duplicate removal, and duration validation.

Organisations should recognise that preprocessing itself may introduce bias. Removing anomalies improves consistency but risks excluding behaviours that may be operationally important. For example, trips exceeding twenty-four hours were treated as anomalies during dataset preprocessing for the majority of analytical use cases, but these records were also specifically kept and analysed as indicators of asset loss and theft risk. There is a balance to be sought between accuracy and capturing the real world in models.

Academic literature consistently identifies veracity as one of the defining characteristics of big data because greater volume often increases opportunities for error propagation (Ward 2013, Katal 2013). Consequently, organisations should develop robust procedures for data validation for large datasets.

---

<h2 class="report-h2">Data Scalability and Distributed Computing Operations</h2>

The second critical issue concerns scalability and the design of distributed execution. 

It is not the case that distributed systems provide scalability simply by adding more compute or memory power to individual nodes, nor by adding more compute nodes to the cluster. While both activities clearly provide some advantages, performance often depends less on the underlying hardware and more on how effectively data is partitioned and moved across the cluster.

The Citi Bike project demonstrated this clearly. A significant majority of the analytic process consisted of 'narrow' transformation operations such as filtering, column selection or pruning, and feature engineering. Narrow operations allow processing to occur locally on a single worker node and/or within a partition. Conversely, 'wide' operations such as count, grouping, aggregation, joins, sorting and machine learning algorithms trigger shuffle operations that required data to be redistributed across worker nodes. These shuffles generated substantial network and (de)serialisation overheads. It is distinctly possible that the cluster spends more time on performing these operations than doing the actual requested calculations (Karau 2026, pp. 169-171).

This illustrates an important trade-off. Adding additional worker nodes increases compute and memory capacity but can also increase task scheduling and communication overheads. As datasets scale, network traffic may become a larger constraint than CPU performance. Furthermore, poor partitioning can create data skew, where a small number of workers process disproportionately large volumes of data, while other nodes remain under-utilised.

<div class="page-break"></div>

**Figure 1: Network shuffle and data skew across worker nodes**

<svg class="report-svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 560" width="980" height="560" font-family="system-ui, -apple-system, &#39;Segoe UI&#39;, Roboto, Helvetica, Arial, sans-serif">
  <defs>
    <marker id="arrow-heavy" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#4F5D2F" />
    </marker>
    <marker id="arrow-med" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#445C9C" />
    </marker>
    <marker id="arrow-light" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#7D7E75" />
    </marker>
  </defs>
  <rect x="0" y="0" width="980" height="560" rx="10" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" />
  <text x="490" y="34" text-anchor="middle" font-size="18" font-weight="700" fill="#2C3E50">
    Network Shuffle &amp; Data Skew Across Worker Nodes (4.0 GB Total)
  </text>
  <rect x="24" y="54" width="330" height="482" rx="10" fill="#F8FAFC" stroke="#2C3E50" stroke-width="1.8" />
  <text x="189" y="80" text-anchor="middle" font-size="14" font-weight="700" fill="#445C9C">Before Shuffle (3 Nodes)</text>
  <rect x="40" y="96" width="298" height="130" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" />
  <text x="54" y="118" font-size="13" font-weight="700" fill="#000000">Worker Node 1</text>
  <text x="324" y="118" text-anchor="end" font-size="12" font-weight="600" fill="#7D7E75">Total: 1.6 GB</text>
  <rect x="54" y="130" width="160" height="36" rx="5" fill="#F3F5EC" stroke="#4F5D2F" stroke-width="1.3" />
  <text x="64" y="153" font-size="12" font-weight="600" fill="#4F5D2F">Part 1A: 1.4 GB</text>
  <rect x="54" y="176" width="84" height="36" rx="5" fill="#EEF2FA" stroke="#445C9C" stroke-width="1.2" />
  <text x="62" y="199" font-size="11.5" font-weight="600" fill="#445C9C">Part 1B: 0.2</text>
  <rect x="40" y="242" width="298" height="130" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" />
  <text x="54" y="264" font-size="13" font-weight="700" fill="#000000">Worker Node 2</text>
  <text x="324" y="264" text-anchor="end" font-size="12" font-weight="600" fill="#7D7E75">Total: 1.0 GB</text>
  <rect x="54" y="276" width="124" height="36" rx="5" fill="#F3F5EC" stroke="#4F5D2F" stroke-width="1.3" />
  <text x="64" y="299" font-size="12" font-weight="600" fill="#4F5D2F">Part 2A: 0.9 GB</text>
  <rect x="54" y="322" width="76" height="36" rx="5" fill="#F1F3F2" stroke="#7D7E75" stroke-width="1.2" />
  <text x="61" y="345" font-size="11.5" font-weight="600" fill="#2C3E50">Part 2B: 0.1</text>
  <rect x="40" y="388" width="298" height="130" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" />
  <text x="54" y="410" font-size="13" font-weight="700" fill="#000000">Worker Node 3</text>
  <text x="324" y="410" text-anchor="end" font-size="12" font-weight="600" fill="#7D7E75">Total: 1.4 GB</text>
  <rect x="54" y="422" width="144" height="36" rx="5" fill="#F3F5EC" stroke="#4F5D2F" stroke-width="1.3" />
  <text x="64" y="445" font-size="12" font-weight="600" fill="#4F5D2F">Part 3A: 1.2 GB</text>
  <rect x="54" y="468" width="84" height="36" rx="5" fill="#F1F3F2" stroke="#7D7E75" stroke-width="1.2" />
  <text x="62" y="491" font-size="11.5" font-weight="600" fill="#2C3E50">Part 3B: 0.2</text>
  <rect x="415" y="54" width="150" height="482" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.6" />
  <text x="490" y="80" text-anchor="middle" font-size="14" font-weight="700" fill="#2C3E50">Network Shuffle</text>
  <text x="490" y="98" text-anchor="middle" font-size="11" fill="#7D7E75">(All-to-All I/O)</text>
  <rect x="432" y="148" width="116" height="44" rx="6" fill="#F3F5EC" stroke="#4F5D2F" stroke-width="1.5" />
  <text x="490" y="168" text-anchor="middle" font-size="12" font-weight="700" fill="#4F5D2F">Heavy Traffic</text>
  <text x="490" y="183" text-anchor="middle" font-size="11" fill="#2C3E50">3.5 GB moved</text>
  <rect x="432" y="294" width="116" height="44" rx="6" fill="#EEF2FA" stroke="#445C9C" stroke-width="1.5" />
  <text x="490" y="314" text-anchor="middle" font-size="12" font-weight="700" fill="#445C9C">Light Traffic</text>
  <text x="490" y="329" text-anchor="middle" font-size="11" fill="#2C3E50">0.3 GB moved</text>
  <rect x="432" y="440" width="116" height="44" rx="6" fill="#F1F3F2" stroke="#7D7E75" stroke-width="1.4" />
  <text x="490" y="460" text-anchor="middle" font-size="12" font-weight="700" fill="#2C3E50">Minimal Traffic</text>
  <text x="490" y="475" text-anchor="middle" font-size="11" fill="#7D7E75">0.2 GB moved</text>
  <rect x="626" y="54" width="330" height="482" rx="10" fill="#F8FAFC" stroke="#2C3E50" stroke-width="1.8" />
  <text x="791" y="80" text-anchor="middle" font-size="14" font-weight="700" fill="#445C9C">After Shuffle (3 Nodes)</text>
  <rect x="642" y="96" width="298" height="130" rx="8" fill="#F7F8F3" stroke="#4F5D2F" stroke-width="1.8" />
  <text x="656" y="118" font-size="13" font-weight="700" fill="#4F5D2F">Worker Node 1 (Hot / Skewed)</text>
  <text x="926" y="118" text-anchor="end" font-size="12" font-weight="700" fill="#4F5D2F">3.5 GB</text>
  <rect x="656" y="130" width="268" height="36" rx="5" fill="#E6EAD9" stroke="#4F5D2F" stroke-width="1.5" />
  <text x="666" y="153" font-size="12" font-weight="700" fill="#000000">Skewed Part A: 2.6 GB (CPU Bottlenecked)</text>
  <rect x="656" y="176" width="128" height="36" rx="5" fill="#F3F5EC" stroke="#2C3E50" stroke-width="1.2" />
  <text x="666" y="199" font-size="12" font-weight="600" fill="#2C3E50">Part B: 0.9 GB</text>
  <rect x="642" y="242" width="298" height="130" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" />
  <text x="656" y="264" font-size="13" font-weight="700" fill="#000000">Worker Node 2 (Under-Utilised)</text>
  <text x="926" y="264" text-anchor="end" font-size="12" font-weight="600" fill="#445C9C">0.3 GB</text>
  <rect x="656" y="276" width="90" height="36" rx="5" fill="#EEF2FA" stroke="#445C9C" stroke-width="1.2" />
  <text x="664" y="299" font-size="11.5" font-weight="600" fill="#445C9C">Part A: 0.2 GB</text>
  <rect x="656" y="322" width="84" height="36" rx="5" fill="#EEF2FA" stroke="#445C9C" stroke-width="1.2" />
  <text x="664" y="345" font-size="11.5" font-weight="600" fill="#445C9C">Part B: 0.1 GB</text>
  <rect x="642" y="388" width="298" height="130" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" />
  <text x="656" y="410" font-size="13" font-weight="700" fill="#000000">Worker Node 3 (Under-Utilised)</text>
  <text x="926" y="410" text-anchor="end" font-size="12" font-weight="600" fill="#7D7E75">0.2 GB</text>
  <rect x="656" y="422" width="84" height="36" rx="5" fill="#F1F3F2" stroke="#7D7E75" stroke-width="1.2" />
  <text x="664" y="445" font-size="11.5" font-weight="600" fill="#2C3E50">Part A: 0.1 GB</text>
  <rect x="656" y="468" width="84" height="36" rx="5" fill="#F1F3F2" stroke="#7D7E75" stroke-width="1.2" />
  <text x="664" y="491" font-size="11.5" font-weight="600" fill="#2C3E50">Part B: 0.1 GB</text>
  <path d="M 214 148 C 320 148, 340 162, 430 162" fill="none" stroke="#4F5D2F" stroke-width="3" marker-end="url(#arrow-heavy)" />
  <path d="M 178 294 C 310 294, 340 170, 430 170" fill="none" stroke="#4F5D2F" stroke-width="2.4" marker-end="url(#arrow-heavy)" />
  <path d="M 198 440 C 325 440, 345 178, 430 178" fill="none" stroke="#4F5D2F" stroke-width="2.8" marker-end="url(#arrow-heavy)" />
  <path d="M 548 164 C 595 164, 605 148, 654 148" fill="none" stroke="#4F5D2F" stroke-width="3.5" marker-end="url(#arrow-heavy)" />
  <path d="M 548 176 C 595 176, 605 194, 654 194" fill="none" stroke="#4F5D2F" stroke-width="2.2" marker-end="url(#arrow-heavy)" />
  <path d="M 138 194 C 290 194, 330 310, 430 310" fill="none" stroke="#445C9C" stroke-width="1.8" marker-end="url(#arrow-med)" />
  <path d="M 130 340 C 280 340, 330 322, 430 322" fill="none" stroke="#445C9C" stroke-width="1.5" marker-end="url(#arrow-med)" />
  <path d="M 548 310 C 595 310, 605 294, 654 294" fill="none" stroke="#445C9C" stroke-width="1.8" marker-end="url(#arrow-med)" />
  <path d="M 548 322 C 595 322, 605 340, 654 340" fill="none" stroke="#445C9C" stroke-width="1.5" marker-end="url(#arrow-med)" />
  <path d="M 138 486 C 280 486, 330 462, 430 462" fill="none" stroke="#7D7E75" stroke-width="1.6" marker-end="url(#arrow-light)" />
  <path d="M 548 456 C 595 456, 605 440, 654 440" fill="none" stroke="#7D7E75" stroke-width="1.5" marker-end="url(#arrow-light)" />
  <path d="M 548 468 C 595 468, 605 486, 654 486" fill="none" stroke="#7D7E75" stroke-width="1.5" marker-end="url(#arrow-light)" />
</svg>

Several optimisation techniques implemented in the project attempted to address these challenges:



- Column pruning reduced the volume of data transferred between workers. 
- DataFrames used repeatedly were cached in memory to avoid rebuilding Directed Acyclic Graph (DAG) execution plans from scratch with each wide operation. 
- Spark parameters such as `spark.sql.shuffle.partitions` were also tuned to influence partition size and task distribution. The number of partitions was calculated as a direct proportion of memory size on each worker node.

These techniques improved performance, but each introduced a trade-off. Caching improved execution speed but increased memory consumption. Larger partition counts increased parallel execution but also increased scheduling overhead for the Master / Driver node.

The dataset contained approximately 27 million records and could fit into the memory of a high-specification workstation, however the distributed Spark architecture was valuable because of iterative workloads, repeated aggregation tasks, and calculation-heavy machine learning operations. Using Spark gives more benefits than simply being able to handle large datasets in memory.

For organisations needing to process Big Data, this is significant because it shows that analytical infrastructure investment decisions should be driven by analytical requirements rather than simply dataset size. Without considering this, infrastructure costs might increase as datasets grow in size, but without delivering proportional performance increases. 

Moreover, if data engineers do not properly consider partitioning and shuffle behaviour, this may prevent organisations from gaining the expected benefits of distributed computing. In High Performance Spark, Karau et al (2026) discuss how performance depends on partition design, memory management, and minimising data movement.

---

<h2 class="report-h2">Governance and Responsible Use of Big Data</h2>

Not all organisational considerations with respect to Big Data are purely technical. Organisations must address governance and responsible use when working with large, real world datasets. 

Big datasets involve multiple processing stages, transformations, and analytical outputs. Without effective governance mechanisms, organisations may struggle to understand how results were produced, where they came from, and ultimately whether they should be trusted. Business decisions that rely on the results of Big Data analytics can be crucial to the prosperity and livelihood of the organisation.

The Citi Bike project required numerous stages of processing, including filtering, feature engineering, aggregation, encoding, scaling, and clustering. Internally, Spark maintains transformation lineage information through DAGs which are available as output within the cluster reporting web application. However, business users typically need more than technical information. Business analysts, managers, auditors and government regulators require transparency regarding how datasets were processed, modified, and what assumptions were applied.

This project addressed this challenge by documenting preprocessing decisions, maintaining a Git commit history, recording AI usage, and justifying analytical choices, as can be found in the "Writ 1" Jupyter notebook. The aim of these records is to allow future users to understand how results were generated; it should be possible to reproduce the same results by following this recipe of steps, or spot any areas of where something is incorrect.

If a machine learning model generates unexpected results, business decision makers must understand how the model was trained. The increasing use of AI tools makes this requirement more urgent; organisations need assurance that generated code, analysis, and interpretations can be trusted and reproduced.

A second concern is responsible data use, including privacy. Although the Citi Bike dataset is publicly available and anonymised, it still contains geospatial and temporal information which can be used to reveal patterns of behaviour. The dataset includes physical locations, which can be used to show rider travel routines and activity hotspots. This could potentially be used for inference about specific individuals when combined with further external datasets. 

In my thirty-year cyber security career I have carried out legitimate analysis of the online presence of high-level executives, and have made exactly these kinds of inferences to pinpoint these high-net-worth individuals. The risk illustrates an important concern with Big Data analytics: richer datasets generate greater value while also increasing privacy risks. Where adversaries are sufficiently motivated and funded, such as nation state actors, and through the use of modern AI models, it is a thin line between providing interesting and useful data, and posing a real danger to individuals.

Retaining highly granular location data may improve prediction and clustering accuracy but increases data privacy risks. Conversely, excessive anonymisation can reduce privacy concerns but may undermine analytical usefulness. Regulatory frameworks such as the UK General Data Protection Regulation (UK GDPR) require organisations to apply principles including data minimisation, processing only for legitimate purposes, and accountability when handling personal data. (European Parliament and Council of the European Union, 2016).

Data governance should not be viewed as a purely compliance exercise but as a requirement for businesses to fully trust data science results. Organisations that fail to recognise these concerns risk undermining confidence in their analytical outputs regardless of their technical processes. Regulators in financial services and insurance markets in particular take a dim view of such behaviour.

---

<h1 class="report-h1">Conclusion</h1>

This review has identified data quality and veracity, scalability through partitioning and shuffle management, and governance through provenance and responsible use as three critical issues organisations must address when analysing big data using distributed systems.

The NYC Citi Bike project demonstrated that successful distributed analytics depends on more than computational power. Data quality challenges required extensive preprocessing to maintain analytical validity while avoiding the loss of meaningful anomalies. Scalability was determined not merely by dataset size but by partitioning strategies, shuffle behaviour, and resource management decisions. Finally, governance and provenance were essential for ensuring analytical outputs remained transparent, reproducible, and trustworthy.

Together, these issues demonstrate that effective big-data analytics requires a combination of technical optimisation, organisational governance, and critical judgement. Distributed platforms such as Apache Spark provide significant analytical capabilities, but organisations must carefully manage the trade-offs associated with data trustworthiness, performance, scalability, and responsible use if they are to realise the full value of big-data systems.


<div class="page-break"></div>


<h1 class="report-h1">References </h1>

- **Babbage, C. (1864).** *Passages from the life of a philosopher* (p. 67). Longman, Green, Longman, Roberts, & Green.
- **European Parliament and Council of the European Union (2016)** *Regulation (EU) 2016/679 of the European Parliament and of the Council of 27 April 2016 on the protection of natural persons with regard to the processing of personal data and on the free movement of such data (United Kingdom General Data Protection Regulation)*. Available at: [https://www.legislation.gov.uk/eur/2016/679/contents](https://www.legislation.gov.uk/eur/2016/679/contents) (Accessed: 29 November 2026).
- **GOV.UK (n.d.)** *Data protection: The UK's data protection legislation*. Available at: [https://www.gov.uk/data-protection](https://www.gov.uk/data-protection) (Accessed: 29 November 2026).
- **Karau, H., Polak, A. and Warren, R. (2026)** *High Performance Spark: Best Practices for Scaling and Optimizing Apache Spark*. 2nd edn. O'Reilly Media.
-  **Katal, A., Wazid, M. and Goudar, R.H. (2013)** *Big Data issues and challenges.* Available at: [https://www.stat.purdue.edu/~doerge/BIOINFORM.D/SPRING16/KatalWazidGoudar_2013.pdf,](https://www.stat.purdue.edu/~doerge/BIOINFORM.D/SPRING16/KatalWazidGoudar_2013.pdf,) (Accessed: 29 October 2026).
- **Ward, J.S. and Barker, A. (2013)** *Undefined By Data: A Survey of Big Data Definitions.* Available at: [https://www.adambarker.org/papers/bigdata_definition.pdf](https://www.adambarker.org/papers/bigdata_definition.pdf) (Accessed: 29 October 2026).

<h2 class="report-h2">Generative AI Statement</h2>

Beyond the use of Gen AI as described below, this report is my own work.

1) The diagram was produced using Google Gemini through a series of refinements from the following initial prompt. The end result was an SVG diagram as mermaid could not be made to meet the complexity required. The palette for the graph was taken from the graphs in Writ 1, and was shared with the LLM in a subsequent prompt.

> *Please can you draw me this concept as a mermaid diagram?
> "As datasets scale, network traffic may become a larger constraint than CPU performance. Furthermore, poor partitioning can create data skew, where a small number of workers process disproportionately large volumes of data, while other nodes remain under-utilised."*

2) Gemini was asked to format new references into Harvard format, although some references are shared with Writ 1.
3) Gemini was asked to perform spelling and grammar checking on the final draft of this document. It helpfully suggested where text could be 'tightened' and superfluous words or phrases removed.
4) The CSS and formating for this document was assisted by Gemini, in order to convert from VSCode MarkDown into a PDF for submission.


