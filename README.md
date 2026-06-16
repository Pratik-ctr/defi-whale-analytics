# DeFi Whale Analytics Platform

## Project Overview

Built an end-to-end Data Engineering and Analytics platform for Ethereum blockchain transaction analysis using Databricks, PySpark, Delta Lake, Machine Learning, and Power BI.

The project processes raw blockchain transactions, engineers wallet behavioral features, applies K-Means clustering to identify wallet personas, and delivers interactive dashboards for whale detection and transaction behavior analysis.

---

## Business Problem

Large cryptocurrency holders ("Whales") can significantly influence market liquidity and asset prices through high-value transactions. Traditional market analysis focuses on price movements but often fails to identify the participants driving those movements.

This project addresses that challenge by analyzing wallet-level transaction behavior and classifying wallets into meaningful behavioral segments.

---

## Architecture

![Architecture](docs/architecture.png)

### Data Flow

Ethereum Transactions Dataset

⬇

Bronze Layer (Raw Data)

⬇

Silver Layer (Data Cleaning & Aggregation)

⬇

Feature Engineering

⬇

K-Means Clustering

⬇

Gold Layer (Wallet Segmentation)

⬇

Power BI Dashboard

---

## Tech Stack

### Data Engineering

* Databricks
* Apache Spark (PySpark)
* Delta Lake

### Machine Learning

* PySpark MLlib
* K-Means Clustering

### Visualization

* Power BI

### Version Control

* Git & GitHub

---

## Dataset

Ethereum blockchain transaction dataset.

### Dataset Statistics

* 100,000 Ethereum transactions processed
* 48,864 unique wallet addresses analyzed
* Wallet behavioral features generated using transaction activity, transaction size, and gas usage

### Dataset Source

The original dataset is not included in this repository due to GitHub file size limitations.

Dataset can be downloaded from:

(https://www.kaggle.com/datasets/blessontomjoseph/ethereum-transactions?utm_source=chatgpt.com)

---

## Medallion Architecture

### Bronze Layer

* Raw Ethereum transaction ingestion
* Schema preservation
* Delta Lake storage

### Silver Layer

* Data cleansing
* Duplicate removal
* Wallet-level aggregation
* Feature engineering

Generated Features:

* Transaction Count
* Total Volume
* Average Transaction Size
* Total Gas Used
* Average Gas Price

### Gold Layer

* K-Means clustering predictions
* Wallet persona classification
* Analytics-ready dataset

---

## Machine Learning

### Feature Engineering

Applied logarithmic transformations to reduce skewness in blockchain transaction distributions.

### Clustering Model

Algorithm:

* K-Means Clustering

Optimal K Value:

* K = 4 (selected using Elbow Method)

Wallet Personas:

* Whale Wallets
* Active Traders
* Regular Users
* Small Wallets

---

## Dashboard Screenshots

### Executive Overview

![Overview](docs/dashboard_overview.png)

### Whale Analytics

![Whales](docs/whale_analytics.png)

### Wallet Behavior Analysis

![Behavior](docs/wallet_behavior.png)

### Cluster Analysis

![Clusters](docs/cluster_analysis.png)

---

## Key Business Insights

* Whale wallets controlled the majority of transaction volume.
* Small wallets represented approximately 70% of total wallet population.
* K-Means clustering successfully identified distinct wallet behavioral patterns.
* Gas usage strongly correlated with high-value wallet activity.
* Wallet segmentation enabled clear differentiation between whales, traders, and regular users.

---

## Repository Structure

```text
defi-whale-analytics
│
├── notebooks
│   ├── 01_Bronze_Load.py
│   ├── 02_Silver_Transform.py
│   ├── 03_Feature_Engineering.py
│   ├── 04_KMeans_Model.py
│   └── 05_Gold_Layer.py
│
├── powerbi
│   └── DeFi_Whale_Analytics.pbix
│
├── docs
│   ├── architecture.png
│   ├── dashboard_overview.png
│   ├── whale_analytics.png
│   ├── wallet_behavior.png
│   └── cluster_analysis.png
│
├── requirements.txt
└── README.md
```

---

## Author

Pratik Patil

Data Engineer | Databricks | PySpark | SQL | Power BI | AWS
