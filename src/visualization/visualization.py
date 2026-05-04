from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col,
    hour,
    month,
    sum as spark_sum,
    count
)

import matplotlib.pyplot as plt

# -----------------------------------
# STEP 1: Create Spark Session
# -----------------------------------
spark = SparkSession.builder \
    .appName("EDA Analytics") \
    .getOrCreate()

# -----------------------------------
# STEP 2: Load Dataset
# -----------------------------------
df = spark.read.csv(
    "data/raw/data.csv",
    header=True,
    inferSchema=True
)

# -----------------------------------
# STEP 3: Cleaning
# -----------------------------------

df = df.filter(col("Quantity") > 0)
df = df.filter(col("UnitPrice") > 0)

# Convert timestamp
from pyspark.sql.functions import to_timestamp

df = df.withColumn(
    "InvoiceDate",
    to_timestamp(
        col("InvoiceDate"),
        "M/d/yyyy H:mm"
    )
)

df = df.dropna(subset=["InvoiceDate"])

# -----------------------------------
# STEP 4: Feature Engineering
# -----------------------------------

df = df.withColumn(
    "Hour",
    hour(col("InvoiceDate"))
)

df = df.withColumn(
    "Month",
    month(col("InvoiceDate"))
)

df = df.withColumn(
    "Sales",
    col("Quantity") * col("UnitPrice")
)

# -----------------------------------
# STEP 5: Analytics
# -----------------------------------

# Orders by hour
orders_by_hour = df.groupBy("Hour") \
    .count() \
    .orderBy("Hour")

# Sales by hour
sales_by_hour = df.groupBy("Hour") \
    .agg(
        spark_sum("Sales").alias("TotalSales")
    ) \
    .orderBy("Hour")

# Sales by month
sales_by_month = df.groupBy("Month") \
    .agg(
        spark_sum("Sales").alias("TotalSales")
    ) \
    .orderBy("Month")

# Top products
top_products = df.groupBy("Description") \
    .agg(
        spark_sum("Quantity").alias("TotalQuantity")
    ) \
    .orderBy(col("TotalQuantity").desc()) \
    .limit(10)

# -----------------------------------
# STEP 6: Convert to Pandas
# -----------------------------------

orders_pd = orders_by_hour.toPandas()
sales_hour_pd = sales_by_hour.toPandas()
sales_month_pd = sales_by_month.toPandas()
products_pd = top_products.toPandas()

# -----------------------------------
# STEP 7: Create Subplots
# -----------------------------------

fig, axes = plt.subplots(
    2, 2,
    figsize=(14, 10)
)

# -----------------------------------
# Graph 1: Orders by Hour
# -----------------------------------

axes[0, 0].plot(
    orders_pd['Hour'],
    orders_pd['count'],
    alpha=0.5
)

axes[0, 0].set_title("Orders by Hour")
axes[0, 0].set_xlabel("Hour")
axes[0, 0].set_ylabel("Orders")

# -----------------------------------
# Graph 2: Sales by Hour
# -----------------------------------

axes[0, 1].bar(
    sales_hour_pd['Hour'],
    sales_hour_pd['TotalSales'],
    alpha=0.5
)

axes[0, 1].set_title("Sales by Hour")
axes[0, 1].set_xlabel("Hour")
axes[0, 1].set_ylabel("Sales")

# -----------------------------------
# Graph 3: Sales by Month
# -----------------------------------

axes[1, 0].bar(
    sales_month_pd['Month'],
    sales_month_pd['TotalSales'],
    alpha=0.5

)

axes[1, 0].set_title("Sales by Month")
axes[1, 0].set_xlabel("Month")
axes[1, 0].set_ylabel("Sales")

# -----------------------------------
# Graph 4: Top Products
# -----------------------------------

axes[1, 1].barh(
    products_pd['Description'],
    products_pd['TotalQuantity']
)

axes[1, 1].set_title("Top 10 Products")
axes[1, 1].set_xlabel("Quantity")
axes[1, 1].set_ylabel("Product")

# -----------------------------------
# Final Layout
# -----------------------------------

for ax in axes.flat:
    ax.grid(True)

plt.tight_layout()

# Save graph
plt.savefig(
    "outputs/graphs/eda_dashboard.png"
)

plt.show()

print("EDA Dashboard Generated Successfully!")

# -----------------------------------
# Stop Spark
# -----------------------------------

spark.stop()