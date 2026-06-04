import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("sales_data.csv")

# Create Revenue Column
df["Revenue"] = df["Quantity"] * df["Price"]

print("\n===== SALES DATA =====")
print(df)

# Total Revenue
total_revenue = df["Revenue"].sum()

# Best Selling Product
best_product = (
    df.groupby("Product")["Quantity"]
    .sum()
    .sort_values(ascending=False)
)

# Revenue by Category
category_revenue = (
    df.groupby("Category")["Revenue"]
    .sum()
)

print("\nTotal Revenue:", total_revenue)

print("\nBest Selling Products:")
print(best_product)

print("\nRevenue By Category:")
print(category_revenue)

# -------------------------
# BAR CHART
# -------------------------
plt.figure(figsize=(8,5))
best_product.plot(kind="bar")

plt.title("Product Sales")
plt.xlabel("Product")
plt.ylabel("Quantity Sold")
plt.tight_layout()
plt.show()

# -------------------------
# PIE CHART
# -------------------------
plt.figure(figsize=(7,7))
category_revenue.plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.ylabel("")
plt.title("Revenue Distribution")
plt.show()

# -------------------------
# LINE CHART
# -------------------------
product_revenue = (
    df.groupby("Product")["Revenue"]
    .sum()
)

plt.figure(figsize=(8,5))
plt.plot(
    product_revenue.index,
    product_revenue.values,
    marker="o"
)

plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()