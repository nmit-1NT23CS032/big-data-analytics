import pandas as pd

def generate_insights(input_path, output_path):

    df = pd.read_csv(input_path)
    insights = []

    cluster_summary = df.groupby('Cluster').mean()
    cluster_counts = df['Cluster'].value_counts()

    avg_quantity = df['Quantity'].mean()
    avg_price = df['UnitPrice'].mean()

    # Identify special clusters
    top_quantity_cluster = cluster_summary['Quantity'].idxmax()
    top_price_cluster = cluster_summary['UnitPrice'].idxmax()
    dominant_cluster = cluster_counts.idxmax()

    for cluster, row in cluster_summary.iterrows():

        quantity_level = "high" if row['Quantity'] > avg_quantity else "low"
        price_level = "high" if row['UnitPrice'] > avg_price else "low"

        if quantity_level == "high" and price_level == "high":
            behavior = "high-value bulk purchases"
        elif quantity_level == "high" and price_level == "low":
            behavior = "bulk budget purchases"
        elif quantity_level == "low" and price_level == "high":
            behavior = "premium selective purchases"
        else:
            behavior = "regular low-volume purchases"

        hour = int(row['Hour'])

        if 6 <= hour < 12:
            time_desc = "morning"
        elif 12 <= hour < 17:
            time_desc = "afternoon"
        elif 17 <= hour < 21:
            time_desc = "evening"
        else:
            time_desc = "night"

        # Extra tagging (this is the key upgrade)
        extra = ""

        if cluster == dominant_cluster:
            extra = " This is the most common customer behavior."
        elif cluster == top_quantity_cluster:
            extra = " This cluster has the highest purchase volume."
        elif cluster == top_price_cluster:
            extra = " This cluster contains the highest priced transactions."

        insight = (
            f"Cluster {cluster} shows {behavior}, typically occurring in the {time_desc} "
            f"(around hour {hour}). Compared to overall data, this cluster has {quantity_level} "
            f"quantity and {price_level} price transactions." + extra
        )

        insights.append(insight)

    # Save insights
    with open(output_path, "w") as f:
        for line in insights:
            f.write(line + "\n")

    print("✅ AI Insights generated!")

    return insights