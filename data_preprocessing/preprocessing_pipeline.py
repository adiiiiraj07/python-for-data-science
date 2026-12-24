# Data Preprocessing - Complete Pipeline

import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

# Creating sample dataset
data = {
    "Age": [20, 25, None, 35, 40],
    "Salary": [20000, 30000, 40000, None, 60000],
    "Department": ["IT", "HR", "Finance", "IT", "HR"]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Separating numerical and categorical columns
numerical_features = ["Age", "Salary"]
categorical_features = ["Department"]

# Numerical preprocessing
numerical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="mean")),
    ("scaler", StandardScaler())
])

# Categorical preprocessing
categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

# Combining both pipelines
preprocessor = ColumnTransformer([
    ("numerical", numerical_pipeline, numerical_features),
    ("categorical", categorical_pipeline, categorical_features)
])

# Applying preprocessing
processed_data = preprocessor.fit_transform(df)

print("\nProcessed Dataset:")
print(processed_data)

print("\nProcessed Shape:", processed_data.shape)
