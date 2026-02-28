from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("TP2_Q1_RDD").getOrCreate()
sc = spark.sparkContext

rdd = sc.textFile("nombres.txt").filter(lambda x: x.strip() != "").map(lambda x: float(x))
moyenne = rdd.sum() / rdd.count()

print(f"\n--- MOYENNE (RDD Manuel) : {moyenne} ---")
spark.stop()