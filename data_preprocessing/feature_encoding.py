# Data Preprocessing - Feature Encoding

import pandas as pd
from sklearn.preprocessing import LabelEncoder, OneHotEncoder

data = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha"],
    "Department": ["IT", "HR", "Finance", "IT"]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Label Encoding
label_encoder = LabelEncoder()

df["Department_Label"] = label_encoder.fit_transform(
    df["Department"]
)

print("\nLabel Encoded Dataset:")
print(df)

# One-Hot Encoding
one_hot_encoder = OneHotEncoder(sparse_output=False)

encoded_data = one_hot_encoder.fit_transform(
    df[["Department"]]
)

encoded_df = pd.DataFrame(
    encoded_data,
    columns=one_hot_encoder.get_feature_names_out(
        ["Department"]
    )
)

print("\nOne-Hot Encoded Dataset:")
print(encoded_df)
