from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col,
    hour,
    to_timestamp
)
from pyspark.ml.feature import VectorAssembler, StandardScaler

# -----------------------------------
# STEP 0: Create Spark Session
# -----------------------------------
spark = SparkSession.builder \
    .appName("Data Preprocessing") \
    .getOrCreate()

# -----------------------------------
# STEP 1: Load Dataset
# -----------------------------------
df = spark.read.csv(
    "data/raw/data.csv",
    header=True,
    inferSchema=False
)

print("Initial Dataset Shape:")
print((df.count(), len(df.columns)))

print("Initial Schema:")
df.printSchema()

# -----------------------------------
# STEP 2: Handle Missing Values
# -----------------------------------

# Remove rows where CustomerID is missing
df = df.dropna(subset=["CustomerID"])

# Fill missing descriptions
df = df.fillna({
    "Description": "Unknown"
})

# -----------------------------------
# STEP 3: Convert Data Types Properly
# -----------------------------------

# Convert numeric columns
df = df.withColumn(
    "Quantity",
    col("Quantity").cast("int")
)

df = df.withColumn(
    "UnitPrice",
    col("UnitPrice").cast("double")
)

# IMPORTANT FIX
# Convert InvoiceDate using correct format
df = df.withColumn(
    "InvoiceDate",
    to_timestamp(
        col("InvoiceDate"),
        "M/d/yyyy H:mm"
    )
)

# Remove invalid dates
df = df.dropna(subset=["InvoiceDate"])

# -----------------------------------
# STEP 4: Remove Invalid Values
# -----------------------------------

df = df.filter(col("Quantity") > 0)
df = df.filter(col("UnitPrice") > 0)

# Remove duplicates
df = df.dropDuplicates()

# -----------------------------------
# STEP 5: Feature Engineering
# -----------------------------------

# Extract hour from timestamp
df = df.withColumn(
    "Hour",
    hour(col("InvoiceDate"))
)

# -----------------------------------
# STEP 6: Drop Irrelevant Columns
# -----------------------------------

columns_to_drop = [
    "InvoiceNo",
    "StockCode",
    "Description",
    "InvoiceDate"
]

df = df.drop(*columns_to_drop)

# -----------------------------------
# STEP 7: Final Null Check
# -----------------------------------

print("Checking Null Values:")

null_df = df.select([
    col(c).isNull().alias(c)
    for c in df.columns
])

null_df.show(5)

# -----------------------------------
# STEP 8: Feature Selection
# -----------------------------------

features = [
    "Quantity",
    "UnitPrice",
    "Hour"
]

assembler = VectorAssembler(
    inputCols=features,
    outputCol="features"
)

df = assembler.transform(df)

# -----------------------------------
# STEP 9: Feature Scaling
# -----------------------------------

scaler = StandardScaler(
    inputCol="features",
    outputCol="scaled_features"
)

scaler_model = scaler.fit(df)

scaled_df = scaler_model.transform(df)

# -----------------------------------
# STEP 10: Final Output
# -----------------------------------

final_df = scaled_df.select(
    "Quantity",
    "UnitPrice",
    "Hour"
    )

print("Processed Data:")
final_df.show(5)

# -----------------------------------
# STEP 11: Save Output
# -----------------------------------

# Convert Spark DataFrame to Pandas
pandas_df = final_df.toPandas()

# Save using pandas instead of Spark
pandas_df.to_csv(
    "data/processed/processed_data.csv",
    index=False
)

print("Preprocessing Completed Successfully!")

# -----------------------------------
# STOP SPARK
# -----------------------------------

spark.stop()