from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("TP1_SQL_R3").getOrCreate()
spark.read.csv("Customer.txt").toDF("id", "date", "nom").createOrReplaceTempView("customer")
spark.read.csv("Order.txt").toDF("id_o", "total").createOrReplaceTempView("orders")

spark.sql("SELECT c.nom, o.total FROM customer c JOIN orders o ON c.id = o.id_o").show()

spark.stop()