from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Requete1_RDD").getOrCreate()
sc = spark.sparkContext

# Chargement du fichier Customer [cite: 25]
cust_data = sc.textFile("Customer.txt")

# Map/Reduce pour extraire le mois et compter [cite: 28, 30, 32]
# La date est en 2eme position (index 1) : "2025-01-10" -> le mois est "01"
month_counts = cust_data.map(lambda line: line.split(",")) \
                        .map(lambda fields: (fields[1].split("/")[1], 1)) \
                        .reduceByKey(lambda a, b: a + b)

print("\n--- Nombre d'achats par mois (Requete 1) ---")
for mois, nb in month_counts.collect():
    print(f"Mois {mois} : {nb} achats")

spark.stop()