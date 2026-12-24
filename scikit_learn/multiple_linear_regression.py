# Scikit-learn - Multiple Linear Regression

import pandas as pd
from sklearn.linear_model import LinearRegression

# Creating sample dataset
data = {
    "Study_Hours": [2, 3, 4, 5, 6, 7, 8, 9],
    "Attendance": [60, 65, 70, 75, 80, 85, 90, 95],
    "Marks": [40, 45, 50, 58, 65, 72, 80, 88]
}

df = pd.DataFrame(data)

# Defining features and target
X = df[["Study_Hours", "Attendance"]]
y = df["Marks"]

# Creating and training model
model = LinearRegression()
model.fit(X, y)

# Making prediction
new_student = pd.DataFrame({
    "Study_Hours": [6],
    "Attendance": [85]
})

prediction = model.predict(new_student)

print("Predicted Marks:", prediction[0])
print("Model Score:", model.score(X, y))
