from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("TP1_RDD_R1").getOrCreate()
sc = spark.sparkContext

# Map: Extraire le mois de la date (index 1) | Reduce: Compter les occurrences
result = sc.textFile("Customer.txt") \
    .map(lambda l: l.split(",")) \
    .filter(lambda f: len(f) >= 2) \
    .map(lambda f: (f[1].split("/")[1], 1)) \
    .reduceByKey(lambda a, b: a + b)

print("\n--- REQUETE 1 (RDD) : Achats par mois ---")
for mois, nb in result.collect():
    print(f"Mois: {mois} | Nombre d'achats: {nb}")

spark.stop()