
import pandas as pd

n = int(input())

records = []

for i in range(n):
    category, value = input().split()
    records.append({
        "category": category,
        "value": value
    })

df = pd.DataFrame(records)

df["value"] = pd.to_numeric(df["value"], errors="coerce")

missing_count = df["value"].isna().sum()

category_means = df.groupby("category")["value"].transform("mean")

df["value"] = df["value"].fillna(category_means)

df.to_csv("cleaned_data.csv", index=False)

print("Missing Values Filled:", missing_count)
print("Final Category Averages:")

averages = df.groupby("category")["value"].mean().sort_index()

for category, average in averages.items():
    print(f"{category}: {average:.2f}")

print("Saved File: cleaned_data.csv")
