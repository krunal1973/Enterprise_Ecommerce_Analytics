import pandas as pd

# Load cleaned dataset
df = pd.read_csv("../Data/cleaned_data/master_ecommerce_data.csv")

# Convert purchase date
df["order_purchase_timestamp"] = pd.to_datetime(
    df["order_purchase_timestamp"]
)

# Reference date
reference_date = (
    df["order_purchase_timestamp"].max()
    + pd.Timedelta(days=1)
)

# Create RFM table
rfm = (
    df.groupby("customer_unique_id")
    .agg(
        Recency=(
            "order_purchase_timestamp",
            lambda x: (reference_date - x.max()).days
        ),
        Frequency=("order_id", "nunique"),
        Monetary=("total_price", "sum")
    )
    .reset_index()
)

# Create R score
rfm["R_Score"] = pd.qcut(
    rfm["Recency"],
    5,
    labels=[5, 4, 3, 2, 1]
)

# Create F score
rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
)

# Create M score
rfm["M_Score"] = pd.qcut(
    rfm["Monetary"],
    5,
    labels=[1, 2, 3, 4, 5]
)

# Create RFM score
rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str)
    + rfm["F_Score"].astype(str)
    + rfm["M_Score"].astype(str)
)

# Customer segmentation
def segment_customer(row):

    if row["RFM_Score"] == "555":
        return "VIP Customer"

    elif row["R_Score"] >= 4 and row["F_Score"] >= 4:
        return "Loyal Customer"

    elif row["R_Score"] <= 2 and row["F_Score"] >= 3:
        return "At Risk Customer"

    else:
        return "Regular Customer"

rfm["Customer_Segment"] = rfm.apply(
    segment_customer,
    axis=1
)

# Segment summary
segment_summary = (
    rfm.groupby("Customer_Segment", as_index=False)
    .agg(
        Customers=("customer_unique_id", "count")
    )
    .sort_values("Customers", ascending=False)
)

# Display results
print("\nCustomer Segment Summary")
print(segment_summary)

# Export reports
rfm.to_csv(
    "../Reports/rfm_customer_analysis.csv",
    index=False
)

segment_summary.to_csv(
    "../Reports/customer_segment_summary.csv",
    index=False
)

print("\nRFM reports exported successfully.")