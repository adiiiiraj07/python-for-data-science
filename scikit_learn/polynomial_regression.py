# Scikit-learn - Polynomial Regression

import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

X = np.array([1, 2, 3, 4, 5, 6]).reshape(-1, 1)
y = np.array([10, 15, 25, 45, 70, 100])

poly = PolynomialFeatures(degree=2)
X_poly = poly.fit_transform(X)

model = LinearRegression()
model.fit(X_poly, y)

prediction = model.predict(
    poly.transform(np.array([[7]]))
)

print("Predicted Value:", prediction[0])
print("Model Score:", model.score(X_poly, y))
