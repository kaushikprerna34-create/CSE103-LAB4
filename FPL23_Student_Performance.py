
import pandas as pd

n = int(input())

records = []

for i in range(n):
    name, m1, m2, m3, attendance = input().split()

    records.append({
        "Name": name,
        "Subject1": int(m1),
        "Subject2": int(m2),
        "Subject3": int(m3),
        "Attendance": int(attendance)
    })

df = pd.DataFrame(records)

# Calculate individual averages
df["Average"] = (
    df["Subject1"] + df["Subject2"] + df["Subject3"]
) / 3

# Pass or Fail
df["Result"] = (
    (df[["Subject1", "Subject2", "Subject3"]] >= 40).all(axis=1)
    & (df["Attendance"] >= 75)
).map({True: "Pass", False: "Fail"})

# Class average
class_average = df["Average"].mean()

# Topper (first student wins in case of tie)
topper_index = df["Average"].idxmax()
topper_name = df.loc[topper_index, "Name"]
topper_average = df.loc[topper_index, "Average"]

# Pass count and failed students
pass_count = (df["Result"] == "Pass").sum()
failed_students = df.loc[df["Result"] == "Fail", "Name"].tolist()

# Save report
df.to_csv("student_report.csv", index=False)

print(f"Class Average: {class_average:.2f}")
print(f"Topper: {topper_name} {topper_average:.2f}")
print("Pass Count:", pass_count)
print("Failed Students:", ", ".join(failed_students) if failed_students else "None")
print("Saved File: student_report.csv")
