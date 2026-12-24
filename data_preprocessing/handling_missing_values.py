# Data Preprocessing - Handling Missing Values

import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer

# Creating sample dataset
data = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan"],
    "Age": [20, 22, np.nan, 24, 21],
    "Salary": [25000, np.nan, 35000, 40000, 30000]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Checking missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Filling missing values using mean
imputer = SimpleImputer(strategy="mean")

df[["Age", "Salary"]] = imputer.fit_transform(
    df[["Age", "Salary"]]
)

print("\nDataset After Handling Missing Values:")
print(df)
