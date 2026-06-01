import pandas as pd

# Load cleaned dataset
df = pd.read_csv("../Data/cleaned_data/master_ecommerce_data.csv")

# Top categories by revenue
top_categories_revenue = (
    df.groupby("product_category_name", as_index=False)
    .agg(
        total_revenue=("total_price", "sum")
    )
    .sort_values("total_revenue", ascending=False)
    .head(10)
)

# Top categories by orders
top_categories_orders = (
    df.groupby("product_category_name", as_index=False)
    .agg(
        total_orders=("order_id", "nunique")
    )
    .sort_values("total_orders", ascending=False)
    .head(10)
)

# Average category price
average_category_price = (
    df.groupby("product_category_name", as_index=False)
    .agg(
        average_price=("price", "mean")
    )
    .sort_values("average_price", ascending=False)
)

# Product summary
product_summary = (
    df.groupby("product_category_name", as_index=False)
    .agg(
        total_revenue=("total_price", "sum"),
        total_orders=("order_id", "nunique"),
        average_price=("price", "mean")
    )
)

# Display results
print("\nTop 10 Categories By Revenue")
print(top_categories_revenue)

print("\nTop 10 Categories By Orders")
print(top_categories_orders)

print("\nTop Categories By Average Price")
print(average_category_price.head(10))

# Export reports
top_categories_revenue.to_csv(
    "../Reports/top_categories_by_revenue.csv",
    index=False
)

top_categories_orders.to_csv(
    "../Reports/top_categories_by_orders.csv",
    index=False
)

product_summary.to_csv(
    "../Reports/product_summary.csv",
    index=False
)

print("\nProduct reports exported successfully.")