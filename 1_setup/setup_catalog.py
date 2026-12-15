# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE CATALOG IF NOT EXISTS ecommerce_project;
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC USE catalog ecommerce_project;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS ecommerce_project.pre_bronze;
# MAGIC CREATE SCHEMA IF NOT EXISTS ecommerce_project.bronze;
# MAGIC CREATE SCHEMA IF NOT EXISTS ecommerce_project.silver;
# MAGIC CREATE SCHEMA IF NOT EXISTS ecommerce_project.gold;

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW DATABASES FROM  ecommerce_project;

# COMMAND ----------

# %sql
# DROP CATALOG IF EXISTS ecommerce CASCADE;