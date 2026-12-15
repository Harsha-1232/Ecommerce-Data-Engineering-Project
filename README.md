
# 🚀 End-to-End E-Commerce Data Engineering Project

## 📌 Project Overview

An end-to-end data engineering project using AWS S3 and Databricks to transform raw e-commerce data into analytics-ready datasets using Medallion Architecture, dimensional modeling, incremental loading and workflow orchestration.

## 🛠️ Technologies Used

![AWS S3](https://img.shields.io/badge/AWS-S3-FF9900?style=for-the-badge)
![Databricks](https://img.shields.io/badge/Databricks-FF3621?style=for-the-badge&logo=databricks&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PySpark](https://img.shields.io/badge/PySpark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=for-the-badge)
![Delta Lake](https://img.shields.io/badge/Delta_Lake-0088CC?style=for-the-badge)
![Unity Catalog](https://img.shields.io/badge/Unity_Catalog-7656B5?style=for-the-badge)

## 🏗️ Project Architecture

```mermaid
flowchart TD
    A[AWS S3] --> B[Pre-Bronze - Raw Data Volume]

    B --> C[Dimension Processing]
    B --> D[Fact Processing]

    C --> E[Bronze Dimensions]
    D --> F[Bronze Order Items]

    E --> G[Silver Dimensions]
    F --> H[Silver Order Items]

    E --> M[Backup Volume]
    F --> M

    G --> I[Gold Dimension Tables]
    H --> J[Gold Fact Table]

    I --> K[Analytics]
    J --> K

    K --> L[Sales Dashboard]

    W[Databricks Workflows] -.-> C
    W -.-> D

    classDef bronze fill:#CD7F32,color:#000
    classDef silver fill:#C0C0C0,color:#000
    classDef gold fill:#FFD700,color:#000
    classDef aws fill:#FF9900,color:#000
    classDef workflow fill:#FF3621,color:#fff

    class E,F bronze
    class G,H silver
    class I,J gold
    class A aws
    class W workflow
```

## 📂 Source Datasets

- Brands
- Category
- Customers
- Date
- Products
- Order Items

## 🔄 Medallion Architecture

| Layer | Description |
|---|---|
| Pre-Bronze | Raw CSV ingestion from AWS S3 into Databricks Volumes |
| Bronze | Schema enforcement, metadata tracking and file archival |
| Silver | Data cleaning, deduplication and standardization |
| Gold | Dimension and fact tables, business transformations and reporting |

## ⭐ Data Modeling

The Gold layer follows a logical star schema.

```mermaid
flowchart TD
    A[Customer Dimension] --> D[Order Items Fact]
    B[Product Dimension] --> D
    C[Date Dimension] --> D

    classDef dim fill:#FFD700,color:#000
    classDef fact fill:#0078D4,color:#fff

    class A,B,C dim
    class D fact
```

## ⚙️ Pipeline Orchestration

Created four Databricks Workflows to orchestrate notebook execution.

| Pipeline | Purpose |
|---|---|
| Dimension Processing | Bronze, Silver and Gold dimension processing |
| Fact Processing | Transactional data processing |
| End-to-End Pipeline | Overall project orchestration |
| Incremental Pipeline | Processing new transactional data |

## ✨ Key Features

- AWS S3 and Databricks integration.
- Full-load and append-based incremental-load logic.
- Separate dimension and fact processing pipelines.
- Data cleansing and business transformations.
- Date-based source file archival.
- Currency conversion into INR.
- Gross revenue, discount, tax and net revenue calculations.
- Automated notebook orchestration using Databricks Workflows.
- Interactive sales analytics dashboard.

## 📊 Project Outcomes

| Component | Count |
|---|---:|
| Source Datasets | 6 |
| Bronze Tables | 6 |
| Silver Tables | 6 |
| Gold Dimension Tables | 3 |
| Gold Fact Tables | 1 |
| Databricks Workflows | 4 |
| Supported Currencies | 7 |
| Loading Strategies | 2 |

## 📈 Sales Analytics Dashboard

The Monthly Product Sales Dashboard provides insights into:

- Total net revenue and units sold.
- Monthly sales and revenue trends.
- Product category performance.
- Order statistics.

<img width="100%" alt="Monthly Product Sales Dashboard" src="https://github.com/user-attachments/assets/212d6d4b-43a3-4301-8a4d-453f32b549aa" />

## 📁 Repository Structure

```text
Ecommerce-Data-Engineering-Project/
├── 1_setup/
├── 2_medallion_processing_dim/
├── 3_medallion_processing_fact/
├── 4_AutomateProcess/
├── 4_incremental_load_fact/
├── S3_Connection/
└── README.md
```

## 🔮 Future Enhancements

- Implement Delta MERGE for duplicate-safe incremental loading.
- Add automated data quality checks.
- Implement pipeline failure notifications.
- Integrate dynamic currency exchange rates.

## 👨‍💻 Author

**Harshavardan Macha**

Aspiring Data Engineer | Python | SQL | PySpark | Databricks | Azure

[LinkedIn](https://www.linkedin.com/in/machaharshavardan1232) |
[GitHub](https://github.com/Harsha-1232) |
[Portfolio](https://portfolio-orcin-one-76.vercel.app/)

---

⭐ If you find this project useful, consider giving it a star.
