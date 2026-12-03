"""RFM customer segmentation on e-commerce transaction data."""
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load data
transactions = pd.read_csv("data/transactions.csv", parse_dates=["transaction_date"])

# 2. RFM metrics (reference date = day after the last transaction)
reference_date = transactions["transaction_date"].max() + pd.Timedelta(days=1)

rfm = transactions.groupby("customer_id").agg(
    last_purchase=("transaction_date", "max"),
    frequency=("transaction_date", "count"),
    monetary=("revenue", "sum"),
).reset_index()

rfm["recency"] = (reference_date - rfm["last_purchase"]).dt.days
rfm = rfm.drop(columns="last_purchase")

# 3. Quartile scores (4 = best)
rfm["r_score"] = pd.qcut(rfm["recency"], q=4, labels=[4, 3, 2, 1])
rfm["f_score"] = pd.qcut(rfm["frequency"], q=4, labels=[1, 2, 3, 4])
rfm["m_score"] = pd.qcut(rfm["monetary"], q=4, labels=[1, 2, 3, 4])
rfm["rfm_score"] = rfm[["r_score", "f_score", "m_score"]].astype(int).sum(axis=1)

# 4. Segments by total score (3-12)
rfm["segment"] = pd.cut(
    rfm["rfm_score"], bins=[0, 3, 6, 9, 12], labels=["Lost", "At Risk", "Regular", "VIP"]
)

# 5. Results
segment_counts = rfm["segment"].value_counts().reindex(["VIP", "Regular", "At Risk", "Lost"])
print("Customers per segment:")
print(segment_counts)

revenue_by_segment = rfm.groupby("segment", observed=False)["monetary"].sum()
print("\nRevenue per segment:")
print(revenue_by_segment)

# 6. Chart
segment_counts.plot(kind="bar", color=["gold", "green", "orange", "red"])
plt.title("Customer Distribution by RFM Segment")
plt.xlabel("Segment")
plt.ylabel("Number of customers")
plt.xticks(rotation=0)
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("images/segment_distribution.png")
plt.show()
