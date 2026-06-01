import pandas as pd

# LOAD DATA

orders = pd.read_csv("../Data/raw_data/olist_orders_dataset.csv")
products = pd.read_csv("../Data/raw_data/olist_products_dataset.csv")
geo = pd.read_csv("../Data/raw_data/olist_geolocation_dataset.csv")

# BEFORE CLEANING

print("\nORDERS SHAPE:", orders.shape)
print("PRODUCTS SHAPE:", products.shape)
print("GEO SHAPE:", geo.shape)

# DATETIME CONVERSION

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    orders[col] = pd.to_datetime(orders[col])

print("\nDatetime conversion completed")

# REMOVE DUPLICATES

duplicates_before = geo.duplicated().sum()

geo = geo.drop_duplicates()

duplicates_after = geo.duplicated().sum()

print("\nGEO DUPLICATES")
print("Before:", duplicates_before)
print("After:", duplicates_after)

# MISSING VALUES

print("\nPRODUCTS MISSING VALUES")
print(products.isnull().sum())

# MEMORY OPTIMIZATION

orders["order_status"] = orders["order_status"].astype("category")

print("\nMemory optimization completed")

# FINAL INFO

print("\nORDERS DATA TYPES")
print(orders.dtypes)

print("\nFINAL GEO SHAPE:", geo.shape)

print("\nORDERS MEMORY USAGE:")
print(round(orders.memory_usage(deep=True).sum() / 1024**2, 2), "MB")