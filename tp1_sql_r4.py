from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("TP1_SQL_R4").getOrCreate()
spark.read.csv("Customer.txt").toDF("id", "date", "nom").createOrReplaceTempView("customer")
spark.read.csv("Order.txt").toDF("id_o", "total").createOrReplaceTempView("orders")

spark.sql("""
    SELECT nom, AVG(CAST(total AS FLOAT)) as moyenne 
    FROM customer c 
    JOIN orders o ON c.id = o.id_o 
    GROUP BY nom
""").show()

spark.stop()