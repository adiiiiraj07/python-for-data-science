# Data Preprocessing - Handling Outliers

import pandas as pd

data = {
    "Salary": [20000, 25000, 30000, 35000, 40000, 45000, 150000]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Calculating quartiles
Q1 = df["Salary"].quantile(0.25)
Q3 = df["Salary"].quantile(0.75)

# Calculating IQR
IQR = Q3 - Q1

# Defining lower and upper limits
lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

# Identifying outliers
outliers = df[
    (df["Salary"] < lower_limit) |
    (df["Salary"] > upper_limit)
]

print("\nOutliers:")
print(outliers)

# Removing outliers
df_cleaned = df[
    (df["Salary"] >= lower_limit) &
    (df["Salary"] <= upper_limit)
]

print("\nDataset After Removing Outliers:")
print(df_cleaned)
