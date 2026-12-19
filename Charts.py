
import pandas as pd
import matplotlib.pyplot as plt

# Read employee data
df = pd.read_csv("employees.csv")

# Chart 1: Average salary per department
avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))
bars = plt.bar(avg_salary.index, avg_salary.values, color="skyblue")

plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

# Display values on bars
for bar in bars:
    value = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        value,
        f"{value:.2f}",
        ha="center",
        va="bottom"
    )

plt.tight_layout()
plt.savefig("average_salary_by_department.png")
plt.close()


# Chart 2: Salary histogram with 5 bins
plt.figure(figsize=(8, 5))

plt.hist(df["salary"], bins=5, color="orange",
         edgecolor="black")

plt.title("Distribution of Employee Salaries")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")

plt.tight_layout()
plt.savefig("salary_histogram.png")
plt.close()


# Chart 3: Scatter plot of ID vs Salary
plt.figure(figsize=(8, 5))

for dept in df["department"].unique():
    data = df[df["department"] == dept]

    plt.scatter(
        data["id"],
        data["salary"],
        label=dept,
        s=80
    )

plt.title("Employee ID vs Salary by Department")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend(title="Department")

plt.tight_layout()
plt.savefig("employee_id_vs_salary.png")
plt.close()


# Chart 4: Monthly sales line chart
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))

plt.plot(
    months,
    sales,
    marker="o",
    color="green",
    linewidth=2,
    markersize=8
)

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)

# Display values on markers
for i, value in enumerate(sales):
    plt.text(i, value + 0.5, str(value), ha="center")

plt.tight_layout()
plt.savefig("monthly_sales_line_chart.png")
plt.close()

print("All 4 charts saved successfully!")
