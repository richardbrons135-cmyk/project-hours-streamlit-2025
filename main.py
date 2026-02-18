import pandas as pd
import os

INPUT_FILE = "data/2025.xlsx"
OUTPUT_FILE = "output/monthly_report.xlsx"

try:
    df = pd.read_excel(INPUT_FILE)
except FileNotFoundError:
    print(f"Error: File not found -> {INPUT_FILE}")
    exit()

required_columns = {"Date", "Project", "Hours"}

if not required_columns.issubset(df.columns):
    print("Error: Excel file must contain columns: Date, Project, Hours")
    exit()

df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.to_period("M")

report = (
    df.groupby(["Month", "Project"])["Hours"]
    .sum()
    .reset_index()
)

pivot_table = report.pivot(
    index="Month",
    columns="Project",
    values="Hours"
)

os.makedirs("output", exist_ok=True)
pivot_table.to_excel(OUTPUT_FILE)

print("Report successfully generated!")
print(f"Saved to: {OUTPUT_FILE}")
