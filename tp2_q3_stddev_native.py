from pyspark.sql import SparkSession
from pyspark.sql.functions import stddev, col

spark = SparkSession.builder.appName("TP2_Q3_Native").getOrCreate()
df = spark.read.text("nombres.txt").toDF("valeur")
df = df.withColumn("valeur", col("valeur").cast("double"))

print("\n--- ÉCART-TYPE (Fonction Native) ---")
df.select(stddev("valeur")).show()
spark.stop()