# Scikit-learn - Encoding Categorical Data

import pandas as pd
from sklearn.preprocessing import LabelEncoder, OneHotEncoder

data = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha"],
    "Department": ["IT", "HR", "Finance", "IT"]
}

df = pd.DataFrame(data)

# Label Encoding
label_encoder = LabelEncoder()
df["Department_Encoded"] = label_encoder.fit_transform(
    df["Department"]
)

# One-Hot Encoding
one_hot_encoder = OneHotEncoder(sparse_output=False)

encoded_data = one_hot_encoder.fit_transform(
    df[["Department"]]
)

encoded_df = pd.DataFrame(
    encoded_data,
    columns=one_hot_encoder.get_feature_names_out(["Department"])
)

print("Original Data:")
print(df)

print("\nOne-Hot Encoded Data:")
print(encoded_df)
