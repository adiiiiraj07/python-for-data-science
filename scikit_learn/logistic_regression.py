# Scikit-learn - Logistic Regression

from sklearn.linear_model import LogisticRegression

X = [
    [1, 40],
    [2, 45],
    [3, 50],
    [4, 55],
    [5, 65],
    [6, 70],
    [7, 80],
    [8, 90]
]

y = [0, 0, 0, 0, 1, 1, 1, 1]

model = LogisticRegression()
model.fit(X, y)

prediction = model.predict([[6, 75]])

print("Prediction:", prediction[0])
print("Class:", "Pass" if prediction[0] == 1 else "Fail")
print("Model Score:", model.score(X, y))
