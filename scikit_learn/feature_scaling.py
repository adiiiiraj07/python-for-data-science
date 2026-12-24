# Scikit-learn - Feature Scaling

import pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler

data = {
    "Age": [20, 25, 30, 35, 40],
    "Salary": [20000, 30000, 40000, 50000, 60000]
}

df = pd.DataFrame(data)

# Standardization
standard_scaler = StandardScaler()
standardized_data = standard_scaler.fit_transform(df)

# Normalization
minmax_scaler = MinMaxScaler()
normalized_data = minmax_scaler.fit_transform(df)

print("Original Data:")
print(df)

print("\nStandardized Data:")
print(standardized_data)

print("\nNormalized Data:")
print(normalized_data)
