import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
# Get the folder where this Python file is saved
folder = Path(__file__).parent
# Load employee data
df = pd.read_csv(folder / "employees.csv")
# --------------------------------
# 1. BAR CHART - Average Salary
# --------------------------------
avg_salary = df.groupby("department")["salary"].mean()
plt.figure(figsize=(8, 5))
bars = plt.bar(avg_salary.index, avg_salary.values)
plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
# Display values on bars
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{height:.0f}",
        ha="center",
        va="bottom"
    )
plt.tight_layout()
plt.savefig(folder / "bar_chart.png")
plt.show()
plt.close()
# --------------------------------
# 2. HISTOGRAM - Employee Salaries
# --------------------------------
plt.figure(figsize=(8, 5))
plt.hist(df["salary"], bins=5, edgecolor="black")
plt.title("Distribution of Employee Salaries")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.savefig(folder / "histogram.png")
plt.show()
plt.close()
# --------------------------------
# 3. SCATTER PLOT - ID vs Salary
# --------------------------------
plt.figure(figsize=(8, 5))
for department in df["department"].unique():
    department_data = df[df["department"] == department]
    plt.scatter(
        department_data["id"],
        department_data["salary"],
        label=department
    )
plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend(title="Department")
plt.tight_layout()
plt.savefig(folder / "scatter_plot.png")
plt.show()
plt.close()
# --------------------------------
# 4. LINE CHART - Monthly Sales
# --------------------------------
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]
plt.figure(figsize=(8, 5))
plt.plot(months, sales, marker="o")
plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(folder / "line_chart.png")
plt.show()
plt.close()
print("All 4 charts have been created and saved successfully!")
