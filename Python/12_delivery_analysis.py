import pandas as pd

# Load cleaned dataset
df = pd.read_csv("../Data/cleaned_data/master_ecommerce_data.csv")

# Average delivery days
average_delivery_days = df["delivery_days"].mean()

# Delivery days by state
delivery_by_state = (
    df.groupby("customer_state", as_index=False)
    .agg(
        average_delivery_days=("delivery_days", "mean")
    )
    .sort_values("average_delivery_days", ascending=False)
)

# Order status distribution
order_status_summary = (
    df.groupby("order_status", as_index=False)
    .agg(
        total_orders=("order_id", "nunique")
    )
    .sort_values("total_orders", ascending=False)
)

# Delivery days by order status
delivery_by_status = (
    df.groupby("order_status", as_index=False)
    .agg(
        average_delivery_days=("delivery_days", "mean")
    )
)

# Display results
print("\nAverage Delivery Days")
print(round(average_delivery_days, 2))

print("\nDelivery Days By State")
print(delivery_by_state.head(10))

print("\nOrder Status Summary")
print(order_status_summary)

print("\nDelivery Days By Status")
print(delivery_by_status)

# Export reports
delivery_by_state.to_csv(
    "../Reports/delivery_by_state.csv",
    index=False
)

order_status_summary.to_csv(
    "../Reports/order_status_summary.csv",
    index=False
)

delivery_by_status.to_csv(
    "../Reports/delivery_by_status.csv",
    index=False
)

print("\nDelivery reports exported successfully.")