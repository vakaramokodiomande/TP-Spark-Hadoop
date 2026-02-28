from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("TP2_Q5_Native").getOrCreate()
df = spark.read.text("nombres.txt").toDF("valeur")

print("\n--- OCCURRENCES (Native) ---")
df.groupBy("valeur").count().orderBy(col("count").desc()).show()
spark.stop()