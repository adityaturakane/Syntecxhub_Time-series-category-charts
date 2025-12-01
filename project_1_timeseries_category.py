import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

df = pd.read_csv("sales.csv")
df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date")
df.set_index("Date", inplace=True)

output_path = Path("output_charts")
output_path.mkdir(exist_ok=True)

plt.figure(figsize=(10,5))
plt.plot(df.index, df["Sales"])
plt.title("Sales Over Time")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.grid(True)
plt.tight_layout()
plt.savefig(output_path / "sales_over_time.png", dpi=300)
plt.close()

monthly_sales = df["Sales"].resample("M").sum()
plt.figure(figsize=(10,5))
plt.plot(monthly_sales.index, monthly_sales)
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.tight_layout()
plt.savefig(output_path / "monthly_sales.png", dpi=300)
plt.close()

quarterly_sales = df["Sales"].resample("Q").sum()
plt.figure(figsize=(10,5))
plt.plot(quarterly_sales.index, quarterly_sales)
plt.title("Quarterly Sales")
plt.xlabel("Quarter")
plt.ylabel("Sales")
plt.grid(True)
plt.tight_layout()
plt.savefig(output_path / "quarterly_sales.png", dpi=300)
plt.close()

category_sales = df.groupby("Category")["Sales"].sum()
plt.figure(figsize=(10,5))
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig(output_path / "category_bar_chart.png", dpi=300)
plt.close()

plt.figure(figsize=(8,8))
category_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Category Share")
plt.ylabel("")
plt.tight_layout()
plt.savefig(output_path / "category_pie_chart.png", dpi=300)
plt.close()

summary = f"""
SALES SUMMARY REPORT
-----------------------
Total Sales: {df['Sales'].sum():,.2f}
Top Category: {category_sales.idxmax()}
Top Category Sales: {category_sales.max():,.2f}
Best Month: {monthly_sales.idxmax().strftime('%B %Y')}
Best Month Sales: {monthly_sales.max():,.2f}
Worst Month: {monthly_sales.idxmin().strftime('%B %Y')}
Worst Month Sales: {monthly_sales.min():,.2f}
Charts saved inside 'output_charts/' folder.
"""

with open("summary.txt", "w") as file:
    file.write(summary)

print("Project completed successfully!")