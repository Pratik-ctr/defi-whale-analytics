# Databricks notebook source
df = spark.table("wallet_features_ml")

# COMMAND ----------

from pyspark.ml.feature import VectorAssembler

assembler = VectorAssembler(
    inputCols=[
        "log_total_volume",
        "log_transaction_count",
        "log_avg_tx_size",
        "log_total_gas_used"
    ],
    outputCol="features"
)

feature_df = assembler.transform(df)

# COMMAND ----------

from pyspark.ml.feature import StandardScaler

scaler = StandardScaler(
    inputCol="features",
    outputCol="scaled_features"
)

scaler_model = scaler.fit(feature_df)

scaled_df = scaler_model.transform(feature_df)

# COMMAND ----------

# DBTITLE 1,Cell 4
scaled_df.describe().show()

# COMMAND ----------

from pyspark.ml.clustering import KMeans

cost = []

for k in range(2,11):

    kmeans = KMeans(
        k=k,
        featuresCol="scaled_features",
        seed=42
    )

    model = kmeans.fit(scaled_df)

    cost.append(
        (k, model.summary.trainingCost)
    )

print(cost)

# COMMAND ----------

import matplotlib.pyplot as plt

k_values = [x[0] for x in cost]
wssse = [x[1] for x in cost]

plt.plot(k_values,wssse,marker='o')
plt.xlabel("K")
plt.ylabel("WSSSE")
plt.title("Elbow Method")
plt.show()

# COMMAND ----------

kmeans = KMeans(
    k=4,
    featuresCol="scaled_features",
    seed=42
)

model = kmeans.fit(scaled_df)

predictions = model.transform(scaled_df)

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

predictions.write \
.mode("overwrite") \
.format("delta") \
.saveAsTable("wallet_cluster_predictions")