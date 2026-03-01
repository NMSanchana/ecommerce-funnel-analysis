import pandas as pd

# Load dataset
df = pd.read_csv("data/ecommerce_funnel_data.csv")

print("Dataset Shape:", df.shape)
print("\nFirst 5 Rows:")
print(df.head())

df["Visit_Date"] = pd.to_datetime(df["Visit_Date"])
df["Month"] = df["Visit_Date"].dt.to_period("M")

# -------------------------------
# 1. Overall Conversion Rate
# -------------------------------

total_sessions = df["Session_ID"].nunique()
total_conversions = df["Payment"].sum()

overall_conversion_rate = (total_conversions / total_sessions) * 100

print("\nOverall Conversion Rate: {:.2f}%".format(overall_conversion_rate))

# -------------------------------
# 2. Funnel Stage Counts
# -------------------------------

homepage = df["Homepage"].sum()
product = df["Product_View"].sum()
cart = df["Add_to_Cart"].sum()
checkout = df["Checkout"].sum()
payment = df["Payment"].sum()

print("\nFunnel Counts:")
print("Homepage:", homepage)
print("Product View:", product)
print("Add to Cart:", cart)
print("Checkout:", checkout)
print("Payment:", payment)

# -------------------------------
# 3. Stage-wise Conversion Rates
# -------------------------------

def conversion_rate(next_stage, current_stage):
    return (next_stage / current_stage) * 100 if current_stage != 0 else 0

print("\nStage-wise Conversion Rates:")
print("Homepage → Product: {:.2f}%".format(conversion_rate(product, homepage)))
print("Product → Cart: {:.2f}%".format(conversion_rate(cart, product)))
print("Cart → Checkout: {:.2f}%".format(conversion_rate(checkout, cart)))
print("Checkout → Payment: {:.2f}%".format(conversion_rate(payment, checkout)))

# -------------------------------
# 4. Revenue Metrics
# -------------------------------

total_revenue = df["Revenue"].sum()
avg_order_value = df[df["Payment"] == 1]["Revenue"].mean()

print("\nRevenue Metrics:")
print("Total Revenue:", total_revenue)
print("Average Order Value: {:.2f}".format(avg_order_value))


# -------------------------------
# 5. Conversion by Device
# -------------------------------

device_group = df.groupby("Device_Type").agg(
    total_sessions=("Session_ID", "count"),
    total_conversions=("Payment", "sum"),
    total_revenue=("Revenue", "sum")
)

device_group["conversion_rate_%"] = (
    device_group["total_conversions"] / device_group["total_sessions"]
) * 100

print("\nConversion by Device:")
print(device_group)

# -------------------------------
# 6. Conversion by Traffic Source
# -------------------------------

traffic_group = df.groupby("Traffic_Source").agg(
    total_sessions=("Session_ID", "count"),
    total_conversions=("Payment", "sum"),
    total_revenue=("Revenue", "sum")
)

traffic_group["conversion_rate_%"] = (
    traffic_group["total_conversions"] / traffic_group["total_sessions"]
) * 100

print("\nConversion by Traffic Source:")
print(traffic_group)

monthly_revenue = df.groupby("Month")["Revenue"].sum()
print("\nMonthly Revenue Trend:")
print(monthly_revenue)

# -------------------------------
# 7. Cohort Analysis
# -------------------------------

df["Visit_Date"] = pd.to_datetime(df["Visit_Date"])

# First purchase month per user
first_purchase = df[df["Payment"] == 1].groupby("User_ID")["Visit_Date"].min().reset_index()
first_purchase["Cohort_Month"] = first_purchase["Visit_Date"].dt.to_period("M")

df = df.merge(first_purchase[["User_ID", "Cohort_Month"]], on="User_ID", how="left")

df["Order_Month"] = df["Visit_Date"].dt.to_period("M")

cohort_data = df[df["Payment"] == 1].groupby(["Cohort_Month", "Order_Month"])["User_ID"].nunique().reset_index()

print("\nCohort Data:")
print(cohort_data.head())


# -------------------------------
# 8. Create Summary Tables for Tableau
# -------------------------------

# Funnel Summary
funnel_summary = pd.DataFrame({
    "Stage": ["Homepage", "Product View", "Add to Cart", "Checkout", "Payment"],
    "Users": [
        df["Homepage"].sum(),
        df["Product_View"].sum(),
        df["Add_to_Cart"].sum(),
        df["Checkout"].sum(),
        df["Payment"].sum()
    ]
})

funnel_summary.to_csv("data/funnel_summary.csv", index=False)

# Device Summary
device_summary = df.groupby("Device_Type").agg(
    Sessions=("Session_ID", "count"),
    Conversions=("Payment", "sum"),
    Revenue=("Revenue", "sum")
).reset_index()

device_summary["Conversion_Rate_%"] = (
    device_summary["Conversions"] / device_summary["Sessions"]
) * 100

device_summary.to_csv("data/device_summary.csv", index=False)

# Traffic Summary
traffic_summary = df.groupby("Traffic_Source").agg(
    Sessions=("Session_ID", "count"),
    Conversions=("Payment", "sum"),
    Revenue=("Revenue", "sum")
).reset_index()

traffic_summary["Conversion_Rate_%"] = (
    traffic_summary["Conversions"] / traffic_summary["Sessions"]
) * 100

traffic_summary.to_csv("data/traffic_summary.csv", index=False)

# Monthly Revenue
monthly_summary = df.groupby("Month")["Revenue"].sum().reset_index()
monthly_summary.to_csv("data/monthly_revenue.csv", index=False)

print("\nSummary files created for Tableau.")

