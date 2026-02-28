from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("TP2_Q2_RDD").getOrCreate()
sc = spark.sparkContext

sorted_rdd = sc.textFile("nombres.txt").map(lambda x: float(x)).sortBy(lambda x: x).zipWithIndex()
count = sorted_rdd.count()

if count % 2 == 1:
    mid = count // 2
    mediane = sorted_rdd.filter(lambda x: x[1] == mid).collect()[0][0]
else:
    mid1, mid2 = (count // 2) - 1, count // 2
    vals = sorted_rdd.filter(lambda x: x[1] in [mid1, mid2]).collect()
    mediane = (vals[0][0] + vals[1][0]) / 2

print(f"\n--- MÉDIANE (RDD Manuel) : {mediane} ---")
spark.stop()