import pandas as pd

# LOAD DATA

customers = pd.read_csv("../Data/raw_data/olist_customers_dataset.csv")

orders = pd.read_csv(
    "../Data/raw_data/olist_orders_dataset.csv",
    parse_dates=[
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]
)

items = pd.read_csv("../Data/raw_data/olist_order_items_dataset.csv")

products = pd.read_csv("../Data/raw_data/olist_products_dataset.csv")

payments = pd.read_csv("../Data/raw_data/olist_order_payments_dataset.csv")

reviews = pd.read_csv("../Data/raw_data/olist_order_reviews_dataset.csv")

# FEATURE ENGINEERING

orders["purchase_year"] = orders["order_purchase_timestamp"].dt.year

orders["purchase_month"] = orders["order_purchase_timestamp"].dt.month

orders["delivery_days"] = (
    orders["order_delivered_customer_date"] -
    orders["order_purchase_timestamp"]
).dt.days

items["total_price"] = (
    items["price"] + items["freight_value"]
)

# MERGE DATA

master_df = orders.merge(
    customers,
    on="customer_id",
    how="left"
)

master_df = master_df.merge(
    items,
    on="order_id",
    how="left"
)

master_df = master_df.merge(
    products,
    on="product_id",
    how="left"
)

master_df = master_df.merge(
    payments,
    on="order_id",
    how="left"
)

master_df = master_df.merge(
    reviews,
    on="order_id",
    how="left"
)

# OUTPUT

print("\nMASTER DATASET SHAPE")
print(master_df.shape)

print("\nMASTER DATASET COLUMNS")
print(master_df.columns.tolist())

print("\nMISSING VALUES")
print(master_df.isnull().sum().sort_values(ascending=False).head(15))

print("\nMEMORY USAGE")
print(round(master_df.memory_usage(deep=True).sum() / 1024**2, 2), "MB")

print("\nFIRST 5 ROWS")
print(master_df.head())
