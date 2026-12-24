# Data Preprocessing - Handling Duplicates

import pandas as pd

data = {
    "Name": ["Amit", "Rahul", "Priya", "Amit", "Sneha"],
    "Age": [20, 22, 21, 20, 24],
    "Salary": [25000, 30000, 35000, 25000, 40000]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Checking duplicate records
print("\nDuplicate Records:")
print(df.duplicated())

# Counting duplicates
print("\nTotal Duplicates:", df.duplicated().sum())

# Removing duplicates
df = df.drop_duplicates()

print("\nDataset After Removing Duplicates:")
print(df)
