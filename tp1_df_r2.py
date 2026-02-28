from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("TP1_DF_R2").getOrCreate()
df = spark.read.csv("Customer.txt").toDF("id", "date", "nom")

# Tri alphabétique
df.orderBy("nom").show()

spark.stop()