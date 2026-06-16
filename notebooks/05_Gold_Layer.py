# Databricks notebook source
predictions = spark.table("wallet_cluster_predictions")

display(predictions)

# COMMAND ----------

predictions.groupBy("prediction").count().show()

# COMMAND ----------

from pyspark.sql.functions import avg

predictions.groupBy("prediction").agg(
    avg("total_volume").alias("avg_volume"),
    avg("transaction_count").alias("avg_tx_count"),
    avg("avg_tx_size").alias("avg_tx_size"),
    avg("total_gas_used").alias("avg_gas")
).show(truncate=False)

# COMMAND ----------

from pyspark.sql.functions import when

gold_df = predictions.withColumn(
    "wallet_type",
    when(predictions.prediction == 0, "Small Wallet")
    .when(predictions.prediction == 1, "Regular User")
    .when(predictions.prediction == 2, "Active Trader")
    .otherwise("Whale")
)

# COMMAND ----------

from pyspark.sql.functions import when

gold_df = gold_df.withColumn(
    "whale_flag",
    when(gold_df.wallet_type == "Whale", 1)
    .otherwise(0)
)

# COMMAND ----------

gold_df.write \
.mode("overwrite") \
.format("delta") \
.saveAsTable("gold_whale_clusters")

# COMMAND ----------

display(
    spark.table("gold_whale_clusters")
)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM gold_whale_clusters
# MAGIC WHERE whale_flag = 1
# MAGIC ORDER BY total_volume DESC
# MAGIC LIMIT 20

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC wallet_type,
# MAGIC COUNT(*) total_wallets
# MAGIC FROM gold_whale_clusters
# MAGIC GROUP BY wallet_type

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC wallet_type,
# MAGIC SUM(total_volume) volume
# MAGIC FROM gold_whale_clusters
# MAGIC GROUP BY wallet_type

# COMMAND ----------


predictions.groupBy("prediction").count().show()

# COMMAND ----------

from pyspark.sql.functions import avg

predictions.groupBy("prediction").agg(
    avg("total_volume").alias("avg_volume"),
    avg("transaction_count").alias("avg_tx_count"),
    avg("avg_tx_size").alias("avg_tx_size"),
    avg("total_gas_used").alias("avg_gas")
).show(truncate=False)

# COMMAND ----------

# DBTITLE 1,Cell 13
# Note: Writing to CSV files on serverless requires a Unity Catalog Volume
# The data is already in the gold_whale_clusters table
# To export: create a volume first, then write to /Volumes/<catalog>/<schema>/<volume>/

# Display the data instead
display(spark.table("gold_whale_clusters"))

# COMMAND ----------

display(spark.table("gold_whale_clusters"))