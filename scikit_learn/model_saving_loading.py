# Scikit-learn - Model Saving and Loading

import joblib
from sklearn.linear_model import LinearRegression

# Creating sample dataset
X = [[1], [2], [3], [4], [5]]
y = [10, 20, 30, 40, 50]

# Training model
model = LinearRegression()
model.fit(X, y)

# Saving model
joblib.dump(model, "linear_model.pkl")

print("Model saved successfully!")

# Loading model
loaded_model = joblib.load("linear_model.pkl")

# Making prediction
prediction = loaded_model.predict([[6]])

print("Prediction for input 6:", prediction[0])
