# src/ml/clustering.py

from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler, StandardScaler
from pyspark.ml.clustering import KMeans

import pandas as pd
import matplotlib.pyplot as plt
import os

# -----------------------------
# Create Spark Session
# -----------------------------
spark = SparkSession.builder \
    .appName("PySpark Clustering") \
    .master("local[*]") \
    .getOrCreate()

# -----------------------------
# Load Processed Data
# -----------------------------
df = spark.read.csv(
    "data/processed/processed_data.csv",
    header=True,
    inferSchema=True
)

# -----------------------------
# Optional Outlier Removal
# -----------------------------
df = df.filter(df.Quantity < 100)
df = df.filter(df.UnitPrice < 100)

# -----------------------------
# Feature Selection
# -----------------------------
feature_cols = [
    "Quantity",
    "UnitPrice",
    "Hour"
]

# -----------------------------
# Convert Features to Vector
# -----------------------------
assembler = VectorAssembler(
    inputCols=feature_cols,
    outputCol="features"
)

data = assembler.transform(df)

# -----------------------------
# Scale Features
# -----------------------------
scaler = StandardScaler(
    inputCol="features",
    outputCol="scaledFeatures",
    withStd=True,
    withMean=True
)

scaler_model = scaler.fit(data)

scaled_data = scaler_model.transform(data)

# -----------------------------
# KMeans Clustering
# -----------------------------
kmeans = KMeans(
    k=3,
    seed=42,
    featuresCol="scaledFeatures"
)

model = kmeans.fit(scaled_data)

# -----------------------------
# Predictions
# -----------------------------
predictions = model.transform(scaled_data)

# -----------------------------
# Show Cluster Counts
# -----------------------------
predictions.groupBy("prediction") \
    .count() \
    .orderBy("prediction") \
    .show()

# -----------------------------
# Save Clustered Data
# -----------------------------
final_df = predictions.select(
    "Quantity",
    "UnitPrice",
    "Hour",
    "prediction"
)
# Convert to Pandas
pandas_df = final_df.toPandas()

# Rename prediction column
pandas_df.rename(
    columns={"prediction": "Cluster"},
    inplace=True
)

# Save CSV
pandas_df.to_csv(
    "data/processed/clustered_data.csv",
    index=False
)



print("✅ Clustered data saved!")

# =====================================================
# VISUALIZATION PART
# =====================================================

def create_plots():

    # -----------------------------
    # Convert Spark DF to Pandas
    # -----------------------------
    pandas_df = final_df.toPandas()

    # Rename column for compatibility
    pandas_df.rename(
        columns={"prediction": "Cluster"},
        inplace=True
    )

    # -----------------------------
    # Create Output Folder
    # -----------------------------
    os.makedirs(
        "outputs/graphs",
        exist_ok=True
    )

    # -----------------------------
    # Create Figure
    # -----------------------------
    fig, axes = plt.subplots(
        1, 3,
        figsize=(18, 5)
    )

    # -----------------------------
    # Plot 1
    # Quantity vs UnitPrice
    # -----------------------------
    axes[0].scatter(
        pandas_df['Quantity'],
        pandas_df['UnitPrice'],
        c=pandas_df['Cluster']
    )

    axes[0].set_xlabel("Quantity")
    axes[0].set_ylabel("UnitPrice")
    axes[0].set_title("Quantity vs UnitPrice")

    # -----------------------------
    # Plot 2
    # Quantity vs Hour
    # -----------------------------
    axes[1].scatter(
        pandas_df['Quantity'],
        pandas_df['Hour'],
        c=pandas_df['Cluster']
    )

    axes[1].set_xlabel("Quantity")
    axes[1].set_ylabel("Hour")
    axes[1].set_title("Quantity vs Hour")

    # -----------------------------
    # Plot 3
    # UnitPrice vs Hour
    # -----------------------------
    axes[2].scatter(
        pandas_df['UnitPrice'],
        pandas_df['Hour'],
        c=pandas_df['Cluster']
    )

    axes[2].set_xlabel("UnitPrice")
    axes[2].set_ylabel("Hour")
    axes[2].set_title("UnitPrice vs Hour")

    # -----------------------------
    # Main Title
    # -----------------------------
    fig.suptitle(
        "Cluster Visualization",
        fontsize=16
    )

    # -----------------------------
    # Layout
    # -----------------------------
    plt.tight_layout()

    # -----------------------------
    # Save Figure
    # -----------------------------
    plt.savefig(
        "outputs/graphs/all_cluster_plots.png"
    )

    # -----------------------------
    # Show Plot
    # -----------------------------
    plt.show()

    print("✅ Visualization completed!")

# -----------------------------
# Run Visualization
# -----------------------------
if __name__ == "__main__":

    create_plots()