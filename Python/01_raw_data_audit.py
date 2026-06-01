import pandas as pd

# LOAD DATASETS
customers = pd.read_csv("../Data/raw_data/olist_customers_dataset.csv")
orders = pd.read_csv("../Data/raw_data/olist_orders_dataset.csv")
items = pd.read_csv("../Data/raw_data/olist_order_items_dataset.csv")
payments = pd.read_csv("../Data/raw_data/olist_order_payments_dataset.csv")
reviews = pd.read_csv("../Data/raw_data/olist_order_reviews_dataset.csv")
products = pd.read_csv("../Data/raw_data/olist_products_dataset.csv")
sellers = pd.read_csv("../Data/raw_data/olist_sellers_dataset.csv")
geo = pd.read_csv("../Data/raw_data/olist_geolocation_dataset.csv")

# STORE DATASETS
datasets = {
    "customers": customers,
    "orders": orders,
    "items": items,
    "payments": payments,
    "reviews": reviews,
    "products": products,
    "sellers": sellers,
    "geo": geo
}

# AUDIT FUNCTION
def audit_data(name, df):

    print("\n" + "=" * 60)
    print(f"DATASET: {name.upper()}")
    print("=" * 60)

    print("\nSHAPE:")
    print(df.shape)

    print("\nCOLUMNS:")
    print(df.columns.tolist())

    print("\nMISSING VALUES:")
    print(df.isnull().sum())

    print("\nDUPLICATE ROWS:")
    print(df.duplicated().sum())

    print("\nDATA TYPES:")
    print(df.dtypes)

    print("\nMEMORY USAGE:")
    print(round(df.memory_usage(deep=True).sum() / 1024**2, 2), "MB")


# RUN AUDIT
for name, df in datasets.items():
    audit_data(name, df)