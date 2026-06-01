import pandas as pd

# Load KPI report
kpi = pd.read_csv("../Reports/kpi_summary.csv")

# Load customer report
customer_summary = pd.read_csv("../Reports/customer_summary.csv")

# Load product report
product_summary = pd.read_csv("../Reports/product_summary.csv")

# Load RFM summary
segment_summary = pd.read_csv("../Reports/customer_segment_summary.csv")

# Load state revenue report
state_revenue = pd.read_csv("../Reports/revenue_by_state.csv")

# Executive summary
print("\nEnterprise Ecommerce Analytics Summary")
print("-" * 50)

print("\nTop 5 States By Revenue")
print(state_revenue.head())

print("\nCustomer Segments")
print(segment_summary)

print("\nKPIs")
print(kpi)

# Create business summary
business_summary = pd.DataFrame({
    "Metric": [
        "Total Revenue",
        "Total Orders",
        "Total Customers"
    ],
    "Value": [
        kpi.loc[kpi["Metric"] == "Total Revenue", "Value"].values[0],
        kpi.loc[kpi["Metric"] == "Total Orders", "Value"].values[0],
        kpi.loc[kpi["Metric"] == "Total Customers", "Value"].values[0]
    ]
})

# Export final report
business_summary.to_csv(
    "../Reports/business_summary.csv",
    index=False
)

print("\nBusiness summary exported successfully.")