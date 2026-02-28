from pyspark.sql import SparkSession
from pyspark.sql.functions import percentile_approx, col

spark = SparkSession.builder.appName("TP2_Q2_Native").getOrCreate()
df = spark.read.text("nombres.txt").toDF("valeur")
df = df.withColumn("valeur", col("valeur").cast("double"))

print("\n--- MÉDIANE (Fonction Native) ---")
df.select(percentile_approx("valeur", 0.5)).show()
spark.stop()