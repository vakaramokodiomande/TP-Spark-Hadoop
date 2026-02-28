from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("TP1_RDD_R4").getOrCreate()
sc = spark.sparkContext

cust = sc.textFile("Customer.txt").map(lambda l: l.split(",")).filter(lambda f: len(f)>=3).map(lambda f: (f[0].strip(), f[2].strip()))
ords = sc.textFile("Order.txt").map(lambda l: l.split(",")).filter(lambda f: len(f)>=2).map(lambda f: (f[0].strip(), float(f[1].strip())))

# 1. Join | 2. Map vers (Nom, (Montant, 1)) | 3. ReduceByKey pour (Somme, Compte)
stats = cust.join(ords) \
    .map(lambda x: (x[1][0], (x[1][1], 1))) \
    .reduceByKey(lambda a, b: (a[0] + b[0], a[1] + b[1])) \
    .map(lambda x: (x[0], x[1][0] / x[1][1]))

print("\n--- REQUETE 4 (RDD) : Moyenne par client ---")
for nom, moyenne in stats.collect():
    print(f"Client: {nom} | Moyenne: {moyenne:.2f}")

spark.stop()