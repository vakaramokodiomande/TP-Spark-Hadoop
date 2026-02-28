from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, col

spark = SparkSession.builder.appName("TP1_DF_R4").getOrCreate()
df_c = spark.read.csv("Customer.txt").toDF("id", "date", "nom")
df_o = spark.read.csv("Order.txt").toDF("id_o", "total").withColumn("total", col("total").cast("float"))

# Moyenne agrégée
df_c.join(df_o, df_c.id == df_o.id_o) \
    .groupBy("nom").agg(avg("total").alias("moyenne_achats")) \
    .show()

spark.stop()