from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Requete3_Join").getOrCreate()
sc = spark.sparkContext

# 1. RDD Clients : (ID, Nom)
cust = sc.textFile("Customer.txt") \
    .map(lambda l: l.split(",")) \
    .filter(lambda f: len(f) >= 3) \
    .map(lambda f: (f[0].strip(), f[2].strip()))

# 2. RDD Commandes : (ID_Client, Total)
# On suppose que Order.txt est : id_client,montant
orders = sc.textFile("Order.txt") \
    .map(lambda l: l.split(",")) \
    .filter(lambda f: len(f) >= 2) \
    .map(lambda f: (f[0].strip(), f[1].strip()))

# 3. Jointure (Join)
# Produit un RDD de type : (ID, (Nom, Total))
joined_rdd = cust.join(orders)

print("\n--- REQUETE 3 : Jointure (Nom et Total) ---")
for client_id, (nom, total) in joined_rdd.collect():
    print(f"Le client {nom} a passe une commande de {total}")

spark.stop()