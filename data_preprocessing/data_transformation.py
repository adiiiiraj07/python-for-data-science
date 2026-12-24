# Data Preprocessing - Data Transformation

import pandas as pd
import numpy as np
from sklearn.preprocessing import FunctionTransformer

data = {
    "Salary": [20000, 30000, 40000, 50000, 60000]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Applying logarithmic transformation
transformer = FunctionTransformer(np.log1p)

transformed_data = transformer.transform(df[["Salary"]])

print("\nLog Transformed Data:")
print(transformed_data)
