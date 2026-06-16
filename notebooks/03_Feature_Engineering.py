# Databricks notebook source
wallet_df = spark.table("silver_wallet_features")

# COMMAND ----------

display(wallet_df)

# COMMAND ----------

wallet_df.describe().show()

# COMMAND ----------

from pyspark.sql.functions import log1p

wallet_df = wallet_df \
.withColumn("log_total_volume", log1p("total_volume")) \
.withColumn("log_transaction_count", log1p("transaction_count")) \
.withColumn("log_avg_tx_size", log1p("avg_tx_size")) \
.withColumn("log_total_gas_used", log1p("total_gas_used"))

# COMMAND ----------

wallet_df.write \
.mode("overwrite") \
.format("delta") \
.saveAsTable("wallet_features_ml")