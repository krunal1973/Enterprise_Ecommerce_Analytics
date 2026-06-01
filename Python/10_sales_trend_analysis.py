import pandas as pd

# Load cleaned dataset
df = pd.read_csv("../Data/cleaned_data/master_ecommerce_data.csv")

# Revenue by year
revenue_by_year = (
    df.groupby("purchase_year", as_index=False)
    .agg(
        total_revenue=("total_price", "sum")
    )
    .sort_values("purchase_year")
)

# Revenue by month
revenue_by_month = (
    df.groupby("purchase_month", as_index=False)
    .agg(
        total_revenue=("total_price", "sum")
    )
)

# Orders by month
orders_by_month = (
    df.groupby("purchase_month", as_index=False)
    .agg(
        total_orders=("order_id", "nunique")
    )
)

# Revenue by quarter
df["purchase_quarter"] = pd.to_datetime(
    df["order_purchase_timestamp"]
).dt.quarter

revenue_by_quarter = (
    df.groupby("purchase_quarter", as_index=False)
    .agg(
        total_revenue=("total_price", "sum")
    )
    .sort_values("purchase_quarter")
)

# Display results
print("\nRevenue By Year")
print(revenue_by_year)

print("\nRevenue By Month")
print(revenue_by_month)

print("\nOrders By Month")
print(orders_by_month)

print("\nRevenue By Quarter")
print(revenue_by_quarter)

# Export reports
revenue_by_year.to_csv(
    "../Reports/revenue_by_year.csv",
    index=False
)

revenue_by_month.to_csv(
    "../Reports/revenue_by_month.csv",
    index=False
)

orders_by_month.to_csv(
    "../Reports/orders_by_month.csv",
    index=False
)

revenue_by_quarter.to_csv(
    "../Reports/revenue_by_quarter.csv",
    index=False
)

print("\nSales trend reports exported successfully.")