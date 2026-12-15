# Databricks notebook source
# MAGIC %sql
# MAGIC /* DELETING ALL THE TABLES */
# MAGIC
# MAGIC -- BRONGE LAYER
# MAGIC DROP TABLE IF EXISTS ecommerce_project.bronze.brz_brands;
# MAGIC DROP TABLE IF EXISTS ecommerce_project.bronze.brz_calendar;
# MAGIC DROP TABLE IF EXISTS ecommerce_project.bronze.brz_category;
# MAGIC DROP TABLE IF EXISTS ecommerce_project.bronze.brz_customers;
# MAGIC DROP TABLE IF EXISTS ecommerce_project.bronze.brz_order_items;
# MAGIC DROP TABLE IF EXISTS ecommerce_project.bronze.brz_products;
# MAGIC
# MAGIC -- SILVER LAYER
# MAGIC DROP TABLE IF EXISTS ecommerce_project.silver.slv_brands;
# MAGIC DROP TABLE IF EXISTS ecommerce_project.silver.slv_calendar;
# MAGIC DROP TABLE IF EXISTS ecommerce_project.silver.slv_category;
# MAGIC DROP TABLE IF EXISTS ecommerce_project.silver.slv_customers;
# MAGIC DROP TABLE IF EXISTS ecommerce_project.silver.slv_order_items;
# MAGIC DROP TABLE IF EXISTS ecommerce_project.silver.slv_products;
# MAGIC
# MAGIC -- GOLD LAYER
# MAGIC DROP TABLE IF EXISTS ecommerce_project.gold.gld_dim_customers;
# MAGIC DROP TABLE IF EXISTS ecommerce_project.gold.gld_dim_date;
# MAGIC DROP TABLE IF EXISTS ecommerce_project.gold.gld_dim_products;
# MAGIC DROP TABLE IF EXISTS ecommerce_project.gold.gld_fact_order_items;