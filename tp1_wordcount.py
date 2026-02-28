from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("TP1_WordCount").getOrCreate()
sc = spark.sparkContext

# Lecture du fichier imposé 
text_file = sc.textFile("5000-8.txt")

# Word Count classique [cite: 20]
words = text_file.flatMap(lambda line: line.split(" "))
word_counts = words.map(lambda word: (word, 1)).reduceByKey(lambda a, b: a + b)

# Filtrer par une lettre (ex: 'S') [cite: 21]
lettre = "S"
filtered = word_counts.filter(lambda x: x[0].upper().startswith(lettre))

print(f"\n--- Resultat Word Count (Lettre {lettre}) ---")
for word, count in filtered.collect():
    print(f"{word}: {count}")

spark.stop()