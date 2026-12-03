
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())

records = []

for i in range(n):
    product, category, quantity, price = input().split()

    records.append({
        "Product": product,
        "Category": category,
        "Quantity": int(quantity),
        "Price": float(price)
    })

df = pd.DataFrame(records)

# Calculate revenue for each record
df["Revenue"] = df["Quantity"] * df["Price"]

# Total revenue
total_revenue = df["Revenue"].sum()
print(f"Total Revenue: {total_revenue:.2f}")

# Product-wise total revenue
product_summary = (
    df.groupby("Product")["Revenue"]
    .sum()
    .reset_index()
)

product_summary = product_summary.sort_values(
    by=["Revenue", "Product"],
    ascending=[False, True]
)

top_product = product_summary.iloc[0]

print(
    f"Top Product: {top_product['Product']} "
    f"{top_product['Revenue']:.2f}"
)

# Category-wise revenue in alphabetical order
category_summary = (
    df.groupby("Category")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("Category")
)

print("Category-wise Revenue:")

for _, row in category_summary.iterrows():
    print(f"{row['Category']}: {row['Revenue']:.2f}")

# Save category report
category_summary.to_csv("category_report.csv", index=False)

# Create Seaborn bar chart
plt.figure(figsize=(8, 5))

sns.barplot(
    data=category_summary,
    x="Category",
    y="Revenue",
    order=category_summary["Category"].tolist()
)

plt.title("Category-wise Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()

plt.savefig("category_sales.png")
plt.close()

print("Saved Files: category_report.csv category_sales.png")
