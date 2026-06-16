# Databricks notebook source
# DBTITLE 1,Cell 1
df = spark.table("bronze_transactions")

# COMMAND ----------

# This code removes rows where any of the columns "from_address", "value", or "block_timestamp" are null.
# If many rows have nulls in these columns, the resulting DataFrame may be empty, leading to a "cancelled" output when displayed.
df = df.na.drop(
    subset=[
        "from_address",
        "value",
        "block_timestamp"
    ]
)

# COMMAND ----------

df = df.dropDuplicates(["hash"])

# COMMAND ----------

from pyspark.sql.functions import col

df = df.withColumn(
    "value_eth",
    col("value") / 1000000000000000000
)

# COMMAND ----------

from pyspark.sql.functions import count, sum, avg

wallet_features = (
    df.groupBy("from_address")
    .agg(
        count("*").alias("transaction_count"),
        sum("value_eth").alias("total_volume"),
        avg("value_eth").alias("avg_tx_size"),
        sum("receipt_gas_used").alias("total_gas_used"),
        avg("gas_price").alias("avg_gas_price")
    )
)

# COMMAND ----------

wallet_features.write \
.mode("overwrite") \
.format("delta") \
.saveAsTable("silver_wallet_features")

# COMMAND ----------

display(wallet_features)

# COMMAND ----------

wallet_features.count()