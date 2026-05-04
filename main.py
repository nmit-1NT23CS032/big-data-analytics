from src.bigdata.pyspark_processing import preprocess_data
from src.ml.clustering import cluster_data
from src.visualization.visualization import create_plots
from src.ai.api_insights import generate_insights

from src.database.db_connection import load_to_db
from src.database.load_data import run_queries

if __name__ == "__main__":

    preprocess_data(
        "data/raw/data.csv",
        "data/processed/processed_data.csv"
    )

    cluster_data(
        "data/processed/processed_data.csv",
        "data/processed/clustered_data.csv"
    )

    # 🔥 SQL PART
    load_to_db("data/processed/clustered_data.csv")
    run_queries()

    create_plots("data/processed/clustered_data.csv")

    generate_insights(
        "data/processed/clustered_data.csv",
        "outputs/reports/insights.txt"
    )