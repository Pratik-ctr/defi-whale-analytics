# Databricks notebook source
# DBTITLE 1,Cell 1
df = spark.read.csv(
    '/Workspace/Users/nolonguseforall@gmail.com/DeFi_Whale_Project/eth_transactions.csv',
    header=True,
    inferSchema=True
)

display(df)

# COMMAND ----------

print(df.count())
print(len(df.columns))

# COMMAND ----------

display(df.limit(10))

# COMMAND ----------

# DBTITLE 1,Cell 4
df.write \
.mode("overwrite") \
.format("delta") \
.saveAsTable("bronze_transactions")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM bronze_transactions
# MAGIC LIMIT 10

# COMMAND ----------

bronze_df = spark.table("bronze_transactions")

print(bronze_df.count())

# COMMAND ----------

