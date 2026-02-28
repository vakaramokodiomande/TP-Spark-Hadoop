from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("TP1_RDD_R3").getOrCreate()
sc = spark.sparkContext

# Préparation des deux RDD en paires (ID, Valeur)
cust = sc.textFile("Customer.txt").map(lambda l: l.split(",")).filter(lambda f: len(f)>=3).map(lambda f: (f[0].strip(), f[2].strip()))
ords = sc.textFile("Order.txt").map(lambda l: l.split(",")).filter(lambda f: len(f)>=2).map(lambda f: (f[0].strip(), f[1].strip()))

# Jointure sur la clé (ID)
result = cust.join(ords)

print("\n--- REQUETE 3 (RDD) : Jointure Nom/Total ---")
for id_c, (nom, total) in result.collect():
    print(f"Client: {nom} | Montant: {total}")

spark.stop()