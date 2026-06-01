import pandas as pd

# Load cleaned dataset
df = pd.read_csv("../Data/cleaned_data/master_ecommerce_data.csv")

# Show available columns
print("\nAvailable Columns:")
print(df.columns.tolist())

# Calculate total revenue
total_revenue = df["total_price"].sum()

# Calculate total orders
total_orders = df["order_id"].nunique()

# Calculate total customers
total_customers = df["customer_unique_id"].nunique()

# Calculate average order value
avg_order_value = total_revenue / total_orders

# Calculate repeat and one-time customers
customer_orders = (
    df.groupby("customer_unique_id")["order_id"]
    .nunique()
    .reset_index(name="order_count")
)

repeat_customers = customer_orders[
    customer_orders["order_count"] > 1
].shape[0]

one_time_customers = customer_orders[
    customer_orders["order_count"] == 1
].shape[0]

# Calculate repeat customer rate
repeat_customer_rate = (
    repeat_customers / total_customers
) * 100

# Display KPI results
print("\nEcommerce KPI Analysis")
print("-" * 40)

print(f"Total Revenue       : ₹{total_revenue:,.2f}")
print(f"Total Orders        : {total_orders:,}")
print(f"Total Customers     : {total_customers:,}")
print(f"Average Order Value : ₹{avg_order_value:,.2f}")
print(f"Repeat Customers    : {repeat_customers:,}")
print(f"One-Time Customers  : {one_time_customers:,}")
print(f"Repeat Rate         : {repeat_customer_rate:.2f}%")

# Create KPI summary
kpi_summary = pd.DataFrame({
    "Metric": [
        "Total Revenue",
        "Total Orders",
        "Total Customers",
        "Average Order Value",
        "Repeat Customers",
        "One-Time Customers",
        "Repeat Customer Rate"
    ],
    "Value": [
        total_revenue,
        total_orders,
        total_customers,
        avg_order_value,
        repeat_customers,
        one_time_customers,
        repeat_customer_rate
    ]
})

# Save KPI summary
kpi_summary.to_csv(
    "../Reports/kpi_summary.csv",
    index=False
)

print("\nKPI summary exported successfully.")