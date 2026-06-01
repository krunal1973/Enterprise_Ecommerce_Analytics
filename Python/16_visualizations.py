import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("../Data/cleaned_data/master_ecommerce_data.csv")

# Create visualizations folder
Path("../Visualizations").mkdir(exist_ok=True)

# Revenue by month
revenue_by_month = (
    df.groupby("purchase_month")["total_price"]
    .sum()
    .reset_index()
)

plt.figure(figsize=(10, 5))
plt.plot(
    revenue_by_month["purchase_month"],
    revenue_by_month["total_price"],
    marker="o"
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.grid(True)
plt.tight_layout()
plt.savefig("../Visualizations/monthly_revenue_trend.png")
plt.close()

# Top 10 categories by revenue
top_categories = (
    df.groupby("product_category_name")["total_price"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 5))
top_categories.sort_values().plot(kind="barh")
plt.title("Top 10 Categories By Revenue")
plt.xlabel("Revenue")
plt.tight_layout()
plt.savefig("../Visualizations/top_categories_by_revenue.png")
plt.close()

# Top 10 states by revenue
top_states = (
    df.groupby("customer_state")["total_price"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 5))
top_states.sort_values().plot(kind="barh")
plt.title("Top 10 States By Revenue")
plt.xlabel("Revenue")
plt.tight_layout()
plt.savefig("../Visualizations/top_states_by_revenue.png")
plt.close()

# Review score distribution
review_distribution = (
    df["review_score"]
    .dropna()
)

plt.figure(figsize=(8, 5))
plt.hist(review_distribution, bins=5)
plt.title("Review Score Distribution")
plt.xlabel("Review Score")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("../Visualizations/review_score_distribution.png")
plt.close()

# Customer segment distribution
segment_summary = pd.read_csv(
    "../Reports/customer_segment_summary.csv"
)

plt.figure(figsize=(8, 5))
plt.pie(
    segment_summary["Customers"],
    labels=segment_summary["Customer_Segment"],
    autopct="%1.1f%%"
)
plt.title("Customer Segment Distribution")
plt.tight_layout()
plt.savefig("../Visualizations/customer_segment_distribution.png")
plt.close()

print("\nVisualizations generated successfully.")
print("\nFiles Created:")
print("monthly_revenue_trend.png")
print("top_categories_by_revenue.png")
print("top_states_by_revenue.png")
print("review_score_distribution.png")
print("customer_segment_distribution.png")