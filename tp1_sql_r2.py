from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("TP1_SQL_R2").getOrCreate()
spark.read.csv("Customer.txt").toDF("id", "date", "nom").createOrReplaceTempView("customer")

spark.sql("SELECT * FROM customer ORDER BY nom").show()

spark.stop()