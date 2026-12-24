# Scikit-learn - Linear Regression

import pandas as pd
from sklearn.linear_model import LinearRegression

# Creating sample dataset
data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6, 7, 8],
    "Marks": [35, 40, 50, 55, 65, 70, 80, 90]
}

df = pd.DataFrame(data)

# Defining features and target
X = df[["Study_Hours"]]
y = df["Marks"]

# Creating and training model
model = LinearRegression()
model.fit(X, y)

# Making prediction
predicted_marks = model.predict(pd.DataFrame({"Study_Hours": [9]}))

print("Predicted marks for 9 study hours:", predicted_marks[0])

# Model details
print("Slope:", model.coef_[0])
print("Intercept:", model.intercept_)
print("Model Score:", model.score(X, y))
