# Databricks notebook source
# MAGIC %md
# MAGIC **Ingestion raw dim data into bronze**

# COMMAND ----------

from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DateType, TimestampType, FloatType
import pyspark.sql.functions as F
from datetime import datetime
import os 

# COMMAND ----------

catalog_name = 'ecommerce_project'

# COMMAND ----------

# MAGIC %md
# MAGIC **Creating archive folder for backup**
# MAGIC

# COMMAND ----------

archive_date = datetime.now().strftime("%Y-%m-%d")
print("Archive date: ",archive_date)


# COMMAND ----------

# MAGIC %md
# MAGIC **COPYING FILES FROM AWS-S3 BUCKET TO DATABRICKS**

# COMMAND ----------

# S3 source
s3_base_path = "s3://harsha-first-project/ecomm_rawdata/Full_load/"

# Databricks Volume destination
volume_base_path = "/Volumes/ecommerce_project/pre_bronze/raw_data"

# Copy each raw-data folder from S3 → Databricks Volume
folders = [
    "brands",
    "products",
    "category",
    "customers",
    "date",
    "order_items"
]

for folder in folders:
    source = f"{s3_base_path}/{folder}/"
    destination = f"{volume_base_path}/{folder}/"

    print(f"Copying {folder}...")
    print(f"FROM: {source}")
    print(f"TO:   {destination}")

    dbutils.fs.mkdirs(destination)
    dbutils.fs.cp(source, destination, recurse=True)

    print(f"✓ {folder} completed\n")

print("All remaining raw folders copied successfully.")