import pandas as pd


# ------------------------------------------------------------
# 1. Data Loading & Inspection
# ------------------------------------------------------------
df = pd.read_csv("company_data.csv")

print("First 10 rows:")
print(df.head(10))

print("\nData types and non-null counts:")
df.info()

print("\nMissing values per column:")
print(df.isnull().sum())

# ------------------------------------------------------------
# 2. Handling Missing Values
# ------------------------------------------------------------
median_salary = df["Salary"].median()
df["Salary"] = df["Salary"].fillna(median_salary)
df["Bonus"] = df["Bonus"].fillna(0)

# ------------------------------------------------------------
# 3. Data Cleaning: split Employee_Name, then drop it
# ------------------------------------------------------------
df[["First_Name", "Last_Name"]] = df["Employee_Name"].str.split(" ", n=1, expand=True)
df = df.drop(columns=["Employee_Name"])

# ------------------------------------------------------------
# 4. Filtering: IT employees with more than 8 years of experience
# ------------------------------------------------------------
Senior_IT = df[(df["Department"] == "IT") & (df["Years_Experience"] > 8)]
print("\nSenior IT employees:")
print(Senior_IT)

# ------------------------------------------------------------
# 5. Performance Mapping
# ------------------------------------------------------------
def get_performance(score):
    if score > 80:
        return "High"
    elif score >= 50:
        return "Medium"
    else:
        return "Low"

df["Performance_Level"] = df["Evaluation_Score"].apply(get_performance)

# ------------------------------------------------------------
# 6. Total salary expense and average evaluation score per Department
# ------------------------------------------------------------
summary = df.groupby("Department").agg(
    Total_Salary=("Salary", "sum"),
    Avg_Evaluation=("Evaluation_Score", "mean"),
)
print("\nDepartment summary:")
print(summary)

# ------------------------------------------------------------
# 7. Top 5 highest-paid employees (names and salaries only)
# ------------------------------------------------------------
top5 = df.sort_values("Salary", ascending=False).head(5)
print("\nTop 5 highest-paid employees:")
print(top5[["First_Name", "Last_Name", "Salary"]])

# ------------------------------------------------------------
# 8. 10% raise for the Sales department only
# ------------------------------------------------------------
df.loc[df["Department"] == "Sales", "Salary"] *= 1.10

# ------------------------------------------------------------
# 9. Export the final DataFrame
# ------------------------------------------------------------
df.to_csv("final_employee_report.csv", index=False)
print("\nSaved final_employee_report.csv")
