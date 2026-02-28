from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("TP1_RDD_R2").getOrCreate()
sc = spark.sparkContext

# SortBy: Trie l'ensemble des enregistrements selon le champ nom (index 2)
result = sc.textFile("Customer.txt") \
    .map(lambda l: l.split(",")) \
    .filter(lambda f: len(f) >= 3) \
    .sortBy(lambda f: f[2].strip())

print("\n--- REQUETE 2 (RDD) : Clients triés par nom ---")
for c in result.collect():
    print(f"ID: {c[0]} | Nom: {c[2]}")

spark.stop()