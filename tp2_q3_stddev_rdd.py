import math
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("TP2_Q3_RDD").getOrCreate()
sc = spark.sparkContext

rdd = sc.textFile("nombres.txt").map(lambda x: float(x)).cache()
n = rdd.count()
mu = rdd.sum() / n
variance = rdd.map(lambda x: (x - mu)**2).sum() / n
ecart_type = math.sqrt(variance)

print(f"\n--- ÉCART-TYPE (RDD Manuel) : {ecart_type:.4f} ---")
spark.stop()
