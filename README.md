# World-Population-Analysis
World Population Analysis using Databricks, PySpark, Delta Tables, SQL and Dashboards.
# World Population Analysis

## 1. Project Overview
This project analyses world population data using Databricks. It explores population distribution across countries and continents using PySpark, Delta Tables, SQL queries, and visual dashboards.

## 2. Tools and Technologies
- Databricks
- PySpark
- Python
- SQL
- Delta Tables
- GitHub

## 3. Dataset
The project uses a Kaggle CSV dataset named `world_population.csv`.

The dataset contains information including:
- Country and capital
- Continent
- Population from 1970 to 2022
- Country area and population density
- Growth rate
- World population percentage

## 4. Data Ingestion
The CSV file was uploaded to Databricks and loaded using PySpark.

Source file location:
`/Volumes/workspace/default/population_data/world_population.csv`

## 5. Data Cleaning and Preparation
The data preparation process included:
- Standardizing column names
- Removing duplicate records
- Removing rows with missing country or continent values
- Trimming text columns
- Converting numerical columns to appropriate data types

## 6. Data Storage
The cleaned dataset was saved as a Delta table:

`workspace.population_analysis.world_population`

## 7. SQL Analysis
Two analytical SQL queries were performed:

1. Top 10 Countries by Population (2022)
2. Population by Continent (2022)

These queries help identify the most populated countries and compare population distribution across continents.

## 8. Dashboard
A Databricks dashboard was created to visualize world population data.

The dashboard includes:
- Population by Continent (2022)
- Top 10 Countries by Population (2022)

## 9. Conclusion
This project demonstrates an end-to-end big data analytics workflow, including data ingestion, cleaning, storage, SQL analysis, and dashboard visualization using Databricks.

## 10. Author
Individual MADSC102 Final Assessment Project.
