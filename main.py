import pandas as pd
import matplotlib.pyplot as plt

# Load the sales dataset
df = pd.read_csv("sales_data.csv")

# Calculate revenue for every order
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

print("\n========== SALES ANALYSIS REPORT ==========")
print(f"Total Sales Revenue: Rs. {df['Revenue'].sum():,.2f}")
print(f"Total Orders: {df['OrderID'].nunique()}")
print(f"Total Products Sold: {df['Quantity'].sum()}")

# Product-wise sales
product_sales = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False)
print("\nProduct-wise Revenue:\n", product_sales)

# City-wise sales
city_sales = df.groupby("City")["Revenue"].sum().sort_values(ascending=False)
print("\nCity-wise Revenue:\n", city_sales)

# Monthly sales
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.strftime("%B")
monthly_sales = df.groupby("Month")["Revenue"].sum()
print("\nMonthly Revenue:\n", monthly_sales)

# Save the cleaned analysis data
df.to_csv("sales_analysis_output.csv", index=False)
print("\nSaved detailed results to sales_analysis_output.csv")

# Create charts
plt.figure(figsize=(8, 5))
product_sales.plot(kind="bar", title="Revenue by Product", xlabel="Product", ylabel="Revenue (Rs.)")
plt.tight_layout()
plt.savefig("product_sales_chart.png")
plt.show()

plt.figure(figsize=(8, 5))
city_sales.plot(kind="bar", title="Revenue by City", xlabel="City", ylabel="Revenue (Rs.)")
plt.tight_layout()
plt.savefig("city_sales_chart.png")
plt.show()

plt.figure(figsize=(8, 5))
monthly_sales.plot(kind="line", marker="o", title="Monthly Sales Trend", xlabel="Month", ylabel="Revenue (Rs.)")
plt.tight_layout()
plt.savefig("monthly_sales_chart.png")
plt.show()
