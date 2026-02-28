from pyspark.sql import SparkSession
from pyspark.sql.functions import split, col

spark = SparkSession.builder.appName("TP1_DF_R1").getOrCreate()
df = spark.read.csv("Customer.txt").toDF("id", "date", "nom")

# Extraction du mois et groupage
df.withColumn("mois", split(col("date"), "/")[1]) \
  .groupBy("mois").count() \
  .show()

spark.stop()