import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())

records = []

for i in range(n):
    label, sales = input().split()
    records.append({
        "label": label,
        "sales": float(sales)
    })

df = pd.DataFrame(records)

total = df["sales"].sum()
highest_index = df["sales"].idxmax()

print(f"Total Sales: {total:.2f}")
print(f"Highest Sales: {df.loc[highest_index, 'label']} {df.loc[highest_index, 'sales']:.2f}")

plt.figure(figsize=(8, 5))
plt.plot(df["label"], df["sales"], marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="label", y="sales",
            order=df["label"].tolist())
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()

print("Charts Saved: sales_line.png sales_bar.png")