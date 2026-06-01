import pandas as pd

# LOAD DATA
customers = pd.read_csv("../Data/raw_data/olist_customers_dataset.csv")
orders = pd.read_csv("../Data/raw_data/olist_orders_dataset.csv")
items = pd.read_csv("../Data/raw_data/olist_order_items_dataset.csv")
products = pd.read_csv("../Data/raw_data/olist_products_dataset.csv")
sellers = pd.read_csv("../Data/raw_data/olist_sellers_dataset.csv")
payments = pd.read_csv("../Data/raw_data/olist_order_payments_dataset.csv")

# PRIMARY KEY VALIDATION
print("\n" + "="*60)
print("PRIMARY KEY VALIDATION")
print("="*60)

tables = {
    "customers": ("customer_id", customers),
    "orders": ("order_id", orders),
    "products": ("product_id", products),
    "sellers": ("seller_id", sellers)
}

for table_name, (key, df) in tables.items():

    duplicates = df[key].duplicated().sum()

    print(f"\n{table_name.upper()}")
    print(f"Primary Key: {key}")
    print(f"Duplicate Keys: {duplicates}")

# FOREIGN KEY VALIDATION
print("\n" + "="*60)
print("FOREIGN KEY VALIDATION")
print("="*60)

# orders -> customers
missing_customers = (
    orders[~orders["customer_id"].isin(customers["customer_id"])]
).shape[0]

print("\nOrders → Customers")
print("Missing Customer References:", missing_customers)

# items -> orders
missing_orders = (
    items[~items["order_id"].isin(orders["order_id"])]
).shape[0]

print("\nItems → Orders")
print("Missing Order References:", missing_orders)

# items -> products
missing_products = (
    items[~items["product_id"].isin(products["product_id"])]
).shape[0]

print("\nItems → Products")
print("Missing Product References:", missing_products)

# items -> sellers
missing_sellers = (
    items[~items["seller_id"].isin(sellers["seller_id"])]
).shape[0]

print("\nItems → Sellers")
print("Missing Seller References:", missing_sellers)

# payments -> orders
missing_payment_orders = (
    payments[~payments["order_id"].isin(orders["order_id"])]
).shape[0]

print("\nPayments → Orders")
print("Missing Order References:", missing_payment_orders)