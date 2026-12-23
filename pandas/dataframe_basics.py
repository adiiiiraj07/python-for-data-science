# Pandas - DataFrame Basics

import pandas as pd

# 1. Creating a DataFrame
data = {
    "Name": ["Adityaraj", "Rahul", "Amit", "Priya"],
    "Age": [20, 21, 19, 20],
    "Course": ["Data Science", "Computer Science", "Statistics", "Data Science"],
    "Marks": [90, 85, 88, 95]
}

df = pd.DataFrame(data)

print("Student Data:")
print(df)

# 2. Displaying first rows
print("\nFirst two rows:")
print(df.head(2))

# 3. Displaying last rows
print("\nLast two rows:")
print(df.tail(2))

# 4. DataFrame information
print("\nDataFrame Shape:", df.shape)
print("Columns:", df.columns)
print("Data Types:\n", df.dtypes)

# 5. Accessing columns
print("\nStudent Names:")
print(df["Name"])

print("\nStudent Marks:")
print(df["Marks"])

# 6. Accessing rows
print("\nFirst Student:")
print(df.iloc[0])

# 7. Selecting specific data
print("\nFirst two students:")
print(df.iloc[0:2])

# 8. Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# 9. Adding a new column
df["Result"] = ["Pass", "Pass", "Pass", "Pass"]

print("\nUpdated DataFrame:")
print(df)
