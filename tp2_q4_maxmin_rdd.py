from pyspark.sql import SparkSession

# Initialisation
spark = SparkSession.builder.appName("TP2_Q4_RDD").getOrCreate()
sc = spark.sparkContext

# Chargement et conversion en float
rdd = sc.textFile("nombres.txt").filter(lambda l: l.strip() != "").map(lambda x: float(x))

# Recherche du Max et du Min
v_max = rdd.max()
v_min = rdd.min()

print("\n" + "="*40)
print(f"VALEUR MAXIMALE : {v_max}")
print(f"VALEUR MINIMALE : {v_min}")
print("="*40 + "\n")

spark.stop()