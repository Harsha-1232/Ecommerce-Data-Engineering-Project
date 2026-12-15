# Ecommerce-Data-Engineering-Project


## Project Overview

This project demonstrates an end-to-end data engineering solution for processing and analyzing e-commerce sales data using AWS S3, Databricks, PySpark, SQL and Delta Lake.

The project implements Medallion Architecture to transform raw data into structured, analytics-ready datasets.

## Technologies Used

![AWS S3](https://img.shields.io/badge/AWS-S3-FF9900?style=for-the-badge)
![Databricks](https://img.shields.io/badge/Databricks-FF3621?style=for-the-badge&logo=databricks&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PySpark](https://img.shields.io/badge/PySpark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=for-the-badge)
![Delta Lake](https://img.shields.io/badge/Delta_Lake-0088CC?style=for-the-badge)
![Unity Catalog](https://img.shields.io/badge/Unity_Catalog-7656B5?style=for-the-badge)

## Project Architecture

```mermaid
flowchart LR
    A[AWS S3] --> B[Pre-Bronze Volumes]
    B --> C[Bronze Layer]
    C --> D[Silver Layer]
    D --> E[Gold Layer]
    E --> F[Sales Dashboard]
```

## Key Features

- Raw data ingestion from AWS S3.
- Data storage using Databricks Volumes.
- Data cleaning and transformation using PySpark.
- Medallion Architecture implementation.
- Dimension and fact table development.
- Incremental data loading.
- Pipeline orchestration using Databricks Workflows.
- Sales analytics and dashboard visualization.

## Source Datasets

- Brands
- Category
- Customers
- Date
- Order Items
- Products

## Business Insights

The Monthly Product Sales Dashboard provides insights into:

- Total net revenue
- Total units sold
- Monthly revenue trends
- Product category performance
- Monthly order statistics

## Project Outcome

Developed a data engineering solution that transforms raw e-commerce data into business-ready datasets for reporting and analytics.

## Reporting
<img width="759" height="279" alt="image" src="https://github.com/user-attachments/assets/212d6d4b-43a3-4301-8a4d-453f32b549aa" />

