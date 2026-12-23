# Pandas - Data Analysis

import pandas as pd

# Creating a dataset
data = {
    "Name": ["Adityaraj", "Rahul", "Amit", "Priya", "Sneha"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [30000, 25000, 35000, 40000, 28000],
    "Experience": [1, 2, 3, 4, 2]
}

df = pd.DataFrame(data)

print("Employee Dataset:")
print(df)

# 1. Basic information
print("\nDataset Information:")
print(df.info())

# 2. Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# 3. Average salary
print("\nAverage Salary:", df["Salary"].mean())

# 4. Highest salary
print("Highest Salary:", df["Salary"].max())

# 5. Lowest salary
print("Lowest Salary:", df["Salary"].min())

# 6. Filtering employees
print("\nEmployees with salary above 30000:")
print(df[df["Salary"] > 30000])

# 7. Sorting employees by salary
print("\nEmployees sorted by salary:")
print(df.sort_values(by="Salary", ascending=False))

# 8. Grouping by department
print("\nAverage Salary by Department:")
print(df.groupby("Department")["Salary"].mean())

# 9. Counting employees by department
print("\nEmployee Count by Department:")
print(df["Department"].value_counts())

# 10. Selecting multiple columns
print("\nEmployee Name and Salary:")
print(df[["Name", "Salary"]])
