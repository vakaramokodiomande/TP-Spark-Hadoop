from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("TP1_SQL_R1").getOrCreate()
spark.read.csv("Customer.txt").toDF("id", "date", "nom").createOrReplaceTempView("customer")

# Requête SQL : Split pour le mois
spark.sql("SELECT split(date, '/')[1] as mois, COUNT(*) as nb_achats FROM customer GROUP BY mois").show()

spark.stop()