# Data Preprocessing - Feature Selection

import pandas as pd
from sklearn.feature_selection import SelectKBest, f_regression

data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6, 7, 8],
    "Attendance": [60, 65, 70, 75, 80, 85, 90, 95],
    "Sleep_Hours": [8, 7, 6, 8, 7, 6, 8, 7],
    "Marks": [35, 40, 50, 55, 65, 70, 80, 90]
}

df = pd.DataFrame(data)

X = df.drop("Marks", axis=1)
y = df["Marks"]

# Selecting best two features
selector = SelectKBest(
    score_func=f_regression,
    k=2
)

selected_features = selector.fit_transform(X, y)

selected_columns = X.columns[selector.get_support()]

print("Selected Features:")
print(selected_columns.tolist())

print("\nFeature Scores:")
print(pd.Series(
    selector.scores_,
    index=X.columns
))
