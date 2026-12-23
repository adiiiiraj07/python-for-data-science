# Pandas - Data Cleaning

import pandas as pd

# Creating a dataset with missing values and duplicates
data = {
    "Name": ["Adityaraj", "Rahul", "Amit", "Priya", "Rahul"],
    "Age": [20, 21, None, 20, 21],
    "Marks": [90, 85, 88, None, 85],
    "City": ["Mumbai", "Pune", "Mumbai", None, "Pune"]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# 1. Checking missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 2. Removing missing values
cleaned_df = df.dropna()
print("\nAfter Removing Missing Values:")
print(cleaned_df)

# 3. Filling missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["City"] = df["City"].fillna("Unknown")

print("\nAfter Filling Missing Values:")
print(df)

# 4. Checking duplicate records
print("\nDuplicate Records:")
print(df.duplicated())

# 5. Removing duplicates
df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df)

# 6. Renaming columns
df = df.rename(columns={"Marks": "Score"})

print("\nAfter Renaming Column:")
print(df)

# 7. Resetting index
df = df.reset_index(drop=True)

print("\nFinal Cleaned Dataset:")
print(df)
