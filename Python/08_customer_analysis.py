import pandas as pd

# Load cleaned dataset
df = pd.read_csv("../Data/cleaned_data/master_ecommerce_data.csv")

# Top customers by revenue
top_customers_revenue = (
    df.groupby("customer_unique_id", as_index=False)
    .agg(
        total_revenue=("total_price", "sum"),
        total_orders=("order_id", "nunique")
    )
    .sort_values("total_revenue", ascending=False)
    .head(10)
)

# Top customers by orders
top_customers_orders = (
    df.groupby("customer_unique_id", as_index=False)
    .agg(
        total_orders=("order_id", "nunique"),
        total_revenue=("total_price", "sum")
    )
    .sort_values("total_orders", ascending=False)
    .head(10)
)

# Customer summary
customer_summary = (
    df.groupby("customer_unique_id", as_index=False)
    .agg(
        total_orders=("order_id", "nunique"),
        total_revenue=("total_price", "sum"),
        average_order_value=("total_price", "mean")
    )
)

# Display results
print("\nTop 10 Customers By Revenue")
print(top_customers_revenue)

print("\nTop 10 Customers By Orders")
print(top_customers_orders)

print("\nCustomer Summary")
print(customer_summary.head())

# Export reports
top_customers_revenue.to_csv(
    "../Reports/top_customers_by_revenue.csv",
    index=False
)

top_customers_orders.to_csv(
    "../Reports/top_customers_by_orders.csv",
    index=False
)

customer_summary.to_csv(
    "../Reports/customer_summary.csv",
    index=False
)

print("\nCustomer reports exported successfully.")