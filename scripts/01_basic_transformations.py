from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("SalesAnalysis").getOrCreate()

df = spark.read.csv("data/sample_sales.csv", header=True, inferSchema=True)

df.show()

# select columns
df.select("customer_id", "amount").show()

# filter
df.filter(df.amount > 500).show()

# new column
df = df.withColumn("amount_with_tax", df.amount * 1.1)

df.show()