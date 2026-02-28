from pyspark.sql import SparkSession

# Initialisation
spark = SparkSession.builder.appName("TP2_Q5_RDD").getOrCreate()
sc = spark.sparkContext

# Algorithme Map/Reduce :
# 1. Map : (nombre, 1)
# 2. ReduceByKey : additionne les 1 pour chaque nombre
# 3. SortBy : trie par le nombre d'apparitions (index 1 du tuple)
counts = sc.textFile("nombres.txt") \
    .filter(lambda l: l.strip() != "") \
    .map(lambda x: (x.strip(), 1)) \
    .reduceByKey(lambda a, b: a + b) \
    .sortBy(lambda x: x[1], ascending=False)

print("\n--- OCCURRENCES (RDD Map/Reduce) ---")
for num, count in counts.collect():
    print(f"Nombre: {num} | Apparitions: {count}")

spark.stop()