from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("TP1_DF_R3").getOrCreate()
df_c = spark.read.csv("Customer.txt").toDF("id", "date", "nom")
df_o = spark.read.csv("Order.txt").toDF("id_o", "total")

# Jointure sur les IDs
df_c.join(df_o, df_c.id == df_o.id_o) \
    .select("nom", "total") \
    .show()

spark.stop()