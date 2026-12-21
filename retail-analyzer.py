import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# File paths
BASE_DIR = Path(__file__).resolve().parent
FILE_PATH = BASE_DIR / "retail_sales.xlsx"
OUTPUT_PATH = BASE_DIR / "retail_analysis.png"

# Load dataset
df = pd.read_excel(FILE_PATH)

print("\n" + "=" * 55)
print("          RETAIL SALES PERFORMANCE ANALYZER")
print("=" * 55)

# Data cleaning
df.columns = df.columns.str.strip()

df = df.drop_duplicates()

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["UnitPrice"] = pd.to_numeric(df["UnitPrice"], errors="coerce")

df = df.dropna(subset=["InvoiceDate", "Quantity", "UnitPrice"])

# Remove cancelled invoices and invalid transactions
df = df[
    (~df["InvoiceNo"].astype(str).str.startswith("C")) &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
].copy()

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Extract date information
df["Year"] = df["InvoiceDate"].dt.year
df["Month"] = df["InvoiceDate"].dt.month
df["MonthName"] = df["InvoiceDate"].dt.strftime("%b")
df["YearMonth"] = df["InvoiceDate"].dt.to_period("M").astype(str)

# ==========================
# KEY BUSINESS METRICS
# ==========================

total_revenue = df["Revenue"].sum()
total_orders = df["InvoiceNo"].nunique()
total_customers = df["CustomerID"].nunique()
total_products = df["Description"].nunique()
average_order_value = total_revenue / total_orders

print("\n📊 KEY BUSINESS METRICS")
print("-" * 40)

print(f"Total Revenue: £{total_revenue:,.2f}")
print(f"Total Orders: {total_orders:,}")
print(f"Total Customers: {total_customers:,}")
print(f"Unique Products: {total_products:,}")
print(f"Average Order Value: £{average_order_value:,.2f}")

# ==========================
# TOP PRODUCTS
# ==========================

print("\n🏆 TOP 10 PRODUCTS BY REVENUE")
print("-" * 40)

top_products = (
    df.groupby("Description")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_products.to_string())

# ==========================
# TOP COUNTRIES
# ==========================

print("\n🌍 TOP 10 COUNTRIES BY REVENUE")
print("-" * 40)

top_countries = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_countries.to_string())

# ==========================
# MONTHLY SALES
# ==========================

monthly_sales = (
    df.groupby("YearMonth")["Revenue"]
    .sum()
    .sort_index()
)

print("\n📅 MONTHLY REVENUE")
print("-" * 40)

print(monthly_sales.to_string())

# ==========================
# CUSTOMER ANALYSIS
# ==========================

customer_revenue = (
    df.groupby("CustomerID")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n👥 TOP 10 CUSTOMERS BY REVENUE")
print("-" * 40)

print(customer_revenue.head(10).to_string())

# ==========================
# BUSINESS INSIGHTS
# ==========================

print("\n💡 BUSINESS INSIGHTS")
print("-" * 40)

best_product = top_products.index[0]
best_country = top_countries.index[0]
best_month = monthly_sales.idxmax()

print(f"Best-selling product by revenue: {best_product}")
print(f"Highest-revenue country: {best_country}")
print(f"Highest-revenue month: {best_month}")

print(
    f"Average revenue per customer: "
    f"£{total_revenue / total_customers:,.2f}"
)

# ==========================
# DATA VISUALIZATION
# ==========================

sns.set_theme(style="whitegrid")

fig, axes = plt.subplots(2, 2, figsize=(17, 12))

# Monthly revenue
monthly_sales.plot(
    kind="line",
    marker="o",
    ax=axes[0, 0]
)

axes[0, 0].set_title("Monthly Revenue Trend")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Revenue (£)")
axes[0, 0].tick_params(axis="x", rotation=45)

# Top products
top_products.sort_values().plot(
    kind="barh",
    ax=axes[0, 1]
)

axes[0, 1].set_title("Top 10 Products by Revenue")
axes[0, 1].set_xlabel("Revenue (£)")

# Top countries
top_countries.sort_values().plot(
    kind="barh",
    ax=axes[1, 0]
)

axes[1, 0].set_title("Top 10 Countries by Revenue")
axes[1, 0].set_xlabel("Revenue (£)")

# Order value distribution
order_revenue = df.groupby("InvoiceNo")["Revenue"].sum()

sns.histplot(
    order_revenue.clip(upper=order_revenue.quantile(0.99)),
    bins=40,
    kde=True,
    ax=axes[1, 1]
)

axes[1, 1].set_title("Order Value Distribution")
axes[1, 1].set_xlabel("Order Value (£)")

plt.tight_layout()

plt.savefig(OUTPUT_PATH, dpi=300, bbox_inches="tight")

print("\n📈 Charts saved as retail_analysis.png")

plt.show()

print("\nAnalysis completed successfully!")