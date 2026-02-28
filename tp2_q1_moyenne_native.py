from pyspark.sql import SparkSession
# Il manquait 'col' dans l'importation ci-dessous
from pyspark.sql.functions import avg, col 

spark = SparkSession.builder.appName("TP2_Q1_Native").getOrCreate()

# Lecture du fichier
df = spark.read.text("nombres.txt").toDF("valeur")
# Maintenant 'col' est reconnu
df = df.withColumn("valeur", col("valeur").cast("double"))

print("\n--- MOYENNE (Fonction Native) ---")
df.select(avg("valeur")).show()

spark.stop()