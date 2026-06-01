import pandas as pd

# Load cleaned dataset
df = pd.read_csv("../Data/cleaned_data/master_ecommerce_data.csv")

# Revenue by state
revenue_by_state = (
    df.groupby("customer_state", as_index=False)
    .agg(
        total_revenue=("total_price", "sum")
    )
    .sort_values("total_revenue", ascending=False)
)

# Orders by state
orders_by_state = (
    df.groupby("customer_state", as_index=False)
    .agg(
        total_orders=("order_id", "nunique")
    )
    .sort_values("total_orders", ascending=False)
)

# Average order value by state
aov_by_state = (
    df.groupby("customer_state", as_index=False)
    .agg(
        average_order_value=("total_price", "mean")
    )
    .sort_values("average_order_value", ascending=False)
)

# Display results
print("\nRevenue By State")
print(revenue_by_state.head(10))

print("\nOrders By State")
print(orders_by_state.head(10))

print("\nAverage Order Value By State")
print(aov_by_state.head(10))

# Export reports
revenue_by_state.to_csv(
    "../Reports/revenue_by_state.csv",
    index=False
)

orders_by_state.to_csv(
    "../Reports/orders_by_state.csv",
    index=False
)

aov_by_state.to_csv(
    "../Reports/aov_by_state.csv",
    index=False
)

print("\nGeographical reports exported successfully.")