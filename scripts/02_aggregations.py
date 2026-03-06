from pyspark.sql.window import Window
from pyspark.sql.functions import lag, rank, sum, col

# running total
window_spec = Window.partitionBy("customer_id").orderBy("order_date")

df.withColumn(
    "running_total",
    sum("amount").over(window_spec)
).show()

# previous order
df.withColumn(
    "previous_amount",
    lag("amount").over(window_spec)
).show()

# ranking customers by revenue
df1 = df.groupBy("customer_id") \
        .agg(sum("amount").alias("revenue"))

window_rank = Window.orderBy(col("revenue").desc())

df1.withColumn("rank", rank().over(window_rank)).show()