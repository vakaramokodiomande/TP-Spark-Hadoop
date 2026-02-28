from pyspark.sql import SparkSession
from pyspark.sql.functions import max, min, col

spark = SparkSession.builder.appName("TP2_Q4_Native").getOrCreate()
df = spark.read.text("nombres.txt").toDF("valeur")
df = df.withColumn("valeur", col("valeur").cast("double"))

print("\n--- MAX & MIN (Fonctions Natives) ---")
df.select(max("valeur"), min("valeur")).show()
spark.stop()

