# Databricks notebook source
file_path = "/Volumes/workspace/default/population_data/world_population.csv"

# COMMAND ----------

df = (spark.read
      .option("header", "true")
      .option("inferSchema", "true")
      .csv(file_path))

# COMMAND ----------

display(df.limit(10))

# COMMAND ----------

df.printSchema()

# COMMAND ----------

print("Total number of records:", df.count())

# COMMAND ----------

from pyspark.sql.functions import col, sum

# Check missing values in every column
missing_values = df.select([
    sum(col(c).isNull().cast("int")).alias(c)
    for c in df.columns
])

display(missing_values)

# COMMAND ----------

duplicate_count = df.count() - df.dropDuplicates().count()

print("Number of duplicate records:", duplicate_count)

# COMMAND ----------

from pyspark.sql.functions import col, trim
import re

# COMMAND ----------

clean_columns = [
    re.sub(r'[^a-zA-Z0-9]+', '_', c.strip()).strip('_').lower()
    for c in df.columns
]

df_clean = df.toDF(*clean_columns)

# COMMAND ----------

df_clean = df_clean.dropDuplicates()

# COMMAND ----------

df_clean = df_clean.dropna(
    subset=["country_territory", "continent"]
)

# COMMAND ----------

text_columns = [
    "cca3", "country_territory", "capital", "continent"
]

for c in text_columns:
    if c in df_clean.columns:
        df_clean = df_clean.withColumn(c, trim(col(c)))

# COMMAND ----------

numeric_columns = [
    "rank",
    "2022_population",
    "2020_population",
    "2015_population",
    "2010_population",
    "2000_population",
    "1990_population",
    "1980_population",
    "1970_population",
    "area_km",
    "density_per_km",
    "growth_rate",
    "world_population_percentage"
]

for c in numeric_columns:
    if c in df_clean.columns:
        df_clean = df_clean.withColumn(
            c, col(c).cast("double")
        )


# COMMAND ----------

display(df_clean.limit(10))

# COMMAND ----------

df_clean.printSchema()

# COMMAND ----------

print("Cleaned records:", df_clean.count())

print("Cleaning completed successfully!")

# COMMAND ----------

table_name = "workspace.population_analysis.world_population"

df_clean.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable(table_name)

print("Delta table created successfully!")

# Verify the saved table
saved_df = spark.table(table_name)

display(saved_df.limit(10))

print("Total records in Delta table:", saved_df.count())


# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     country_territory,
# MAGIC     continent,
# MAGIC     `2022_population`
# MAGIC FROM workspace.population_analysis.world_population
# MAGIC ORDER BY `2022_population` DESC
# MAGIC LIMIT 10;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     continent,
# MAGIC     SUM(`2022_population`) AS total_population_2022
# MAGIC FROM workspace.population_analysis.world_population
# MAGIC GROUP BY continent
# MAGIC ORDER BY total_population_2022 DESC;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     country_territory,
# MAGIC     `2022_population`
# MAGIC FROM workspace.population_analysis.world_population
# MAGIC ORDER BY `2022_population` DESC
# MAGIC LIMIT 10;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     continent,
# MAGIC     SUM(`2022_population`) AS total_population_2022
# MAGIC FROM workspace.population_analysis.world_population
# MAGIC GROUP BY continent
# MAGIC ORDER BY total_population_2022 DESC;