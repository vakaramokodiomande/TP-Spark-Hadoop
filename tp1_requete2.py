from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Requete2_Sort").getOrCreate()
sc = spark.sparkContext

# 1. Chargement
raw_data = sc.textFile("Customer.txt")

# 2. Transformation et Tri
# On découpe, on filtre les lignes vides, et on trie par le nom (index 2)
sorted_customers = raw_data.map(lambda line: line.split(",")) \
    .filter(lambda fields: len(fields) >= 3) \
    .sortBy(lambda fields: fields[2].strip().upper()) # .upper() pour un tri cohérent

print("\n" + "="*50)
print("REQUETE 2 : CLIENTS TRIES PAR NOM")
print("="*50)

# Affichage du résultat
for c in sorted_customers.collect():
    print(f"ID: {c[0].strip()} | Date: {c[1].strip()} | Nom: {c[2].strip()}")

print("="*50 + "\n")

spark.stop()