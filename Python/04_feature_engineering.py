import pandas as pd

# LOAD DATA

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

# ORDER FEATURES

orders["purchase_year"] = orders["order_purchase_timestamp"].dt.year

orders["purchase_month"] = orders["order_purchase_timestamp"].dt.month

orders["purchase_day"] = orders["order_purchase_timestamp"].dt.day

orders["purchase_hour"] = orders["order_purchase_timestamp"].dt.hour

orders["purchase_day_name"] = orders["order_purchase_timestamp"].dt.day_name()

# DELIVERY FEATURES

orders["delivery_days"] = (
    orders["order_delivered_customer_date"] -
    orders["order_purchase_timestamp"]
).dt.days

orders["estimated_delivery_days"] = (
    orders["order_estimated_delivery_date"] -
    orders["order_purchase_timestamp"]
).dt.days

orders["delivery_delay"] = (
    orders["order_delivered_customer_date"] >
    orders["order_estimated_delivery_date"]
)

# SALES FEATURES

items["total_price"] = (
    items["price"] + items["freight_value"]
)

# OUTPUT

print("\nORDERS FEATURES")
print(orders[[
    "purchase_year",
    "purchase_month",
    "purchase_day_name",
    "delivery_days",
    "delivery_delay"
]].head())

print("\nITEMS FEATURES")
print(items[[
    "price",
    "freight_value",
    "total_price"
]].head())

print("\nDELIVERY DELAY COUNTS")
print(orders["delivery_delay"].value_counts())