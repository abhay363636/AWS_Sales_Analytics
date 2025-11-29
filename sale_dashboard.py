import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned CSV (download it from S3 manually or via boto3)
df = pd.read_csv('cleaned_sales.csv')

# Convert order_date to date format
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')

# Extract year-month
df['month'] = df['order_date'].dt.to_period('M').astype(str)

# ------------------------
# 1. TOTAL REVENUE
# ------------------------
total_revenue = df['total_amount'].sum()
print("TOTAL REVENUE:", round(total_revenue, 2))

# ------------------------
# 2. MONTHLY REVENUE TREND
# ------------------------
monthly = df.groupby('month')['total_amount'].sum().reset_index()

plt.figure(figsize=(12,6))
plt.plot(monthly['month'], monthly['total_amount'], marker='o')
plt.xticks(rotation=90)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("monthly_revenue_trend.png")
plt.close()

# ------------------------
# 3. TOP 10 PRODUCTS
# ------------------------
top_products = (
    df.groupby('product')['total_amount']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12,6))
top_products.plot(kind='bar')
plt.title("Top 10 Products by Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_products.png")
plt.close()

# ------------------------
# 4. CATEGORY SHARE (PIE)
# ------------------------
category = df.groupby('category')['total_amount'].sum()

plt.figure(figsize=(8,8))
category.plot(kind='pie', autopct='%1.1f%%')
plt.title("Revenue Share by Category")
plt.ylabel("")
plt.savefig("category_share.png")
plt.close()

# ------------------------
# 5. REGION-WISE REVENUE
# ------------------------
region = df.groupby('region')['total_amount'].sum()

plt.figure(figsize=(8,6))
region.plot(kind='bar', color='orange')
plt.title("Region-wise Revenue")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("region_revenue.png")
plt.close()
