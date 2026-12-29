import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student_marks.csv")

print("Missing values before cleaning:")
print(df.isna().sum())

df = df.dropna(subset=["student_name", "marks"]).copy()
df["marks"] = pd.to_numeric(df["marks"], errors="coerce")
df = df.dropna(subset=["marks"])
df = df[df["marks"].between(0, 100)]

df["grade"] = pd.cut(
    df["marks"],
    bins=[-1, 59, 69, 79, 89, 100],
    labels=["F", "D", "C", "B", "A"]
)

print(f"Average marks: {df['marks'].mean():.2f}")
print(df)

grade_counts = df["grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)
grade_counts.plot(kind="bar", figsize=(8, 5), title="Student Grade Distribution")
plt.xlabel("Grade")
plt.ylabel("Number of Students")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
