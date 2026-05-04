import sqlite3
import pandas as pd

def load_to_db(csv_path):

    # Create connection
    conn = sqlite3.connect(
        "data/database.db"
    )

    # Read CSV
    df = pd.read_csv("data/processed/clustered_data.csv")

    # Load into SQL table
    df.to_sql(
        "transactions",
        conn,
        if_exists="replace",
        index=False
    )

    # Close connection
    conn.close()
if __name__ == "__main__":

    load_to_db(
        "data/processed/clustered_data.csv"
    )

    print("✅ Data loaded into SQLite database")