import sqlite3

def run_queries():

    conn = sqlite3.connect("data/database.db")

    cursor = conn.cursor()

    # -----------------------------------
    # 1. Avg Price per Hour
    # -----------------------------------
    print("\n📊 Avg Price per Hour:")

    for row in cursor.execute(
        "SELECT Hour, AVG(UnitPrice) FROM transactions GROUP BY Hour"
    ):
        print(row)

    # -----------------------------------
    # 2. Cluster Distribution
    # -----------------------------------
    print("\n📊 Cluster Distribution:")

    for row in cursor.execute(
        "SELECT Cluster, COUNT(*) FROM transactions GROUP BY Cluster"
    ):
        print(row)

    # -----------------------------------
    # 3. High Quantity Transactions
    # -----------------------------------
    print("\n📊 High Quantity Transactions:")

    for row in cursor.execute(
        "SELECT * FROM transactions WHERE Quantity > 40 LIMIT 10"
    ):
        print(row)

    # -----------------------------------
    # 4. Peak Shopping Hours
    # -----------------------------------
    print("\n📊 Peak Shopping Hours:")

    for row in cursor.execute(
        "SELECT Hour, COUNT(*) FROM transactions GROUP BY Hour ORDER BY COUNT(*) DESC LIMIT 5"
    ):
        print(row)

    # -----------------------------------
    # 5. Top Quantity Transactions
    # -----------------------------------
    print("\n📊 Top Quantity Transactions:")

    for row in cursor.execute(
        "SELECT Quantity, UnitPrice, Cluster FROM transactions ORDER BY Quantity DESC LIMIT 10"
    ):
        print(row)

    # -----------------------------------
    # 6. Transactions Per Hour
    # -----------------------------------
    print("\n📊 Transactions Per Hour:")

    for row in cursor.execute(
        "SELECT Hour, COUNT(*) FROM transactions GROUP BY Hour ORDER BY Hour"
    ):
        print(row)

    # -----------------------------------
    # 7. Avg Quantity per Cluster
    # -----------------------------------
    print("\n📊 Avg Quantity per Cluster:")

    for row in cursor.execute(
        "SELECT Cluster, AVG(Quantity) FROM transactions GROUP BY Cluster"
    ):
        print(row)

    # -----------------------------------
    # 8. Avg Sales per Cluster
    # -----------------------------------
    print("\n📊 Avg Sales per Cluster:")

    for row in cursor.execute(
        "SELECT Cluster, AVG(Quantity * UnitPrice) FROM transactions GROUP BY Cluster"
    ):
        print(row)



if __name__ == "__main__":

    run_queries()