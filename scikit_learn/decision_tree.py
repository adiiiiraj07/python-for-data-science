# Scikit-learn - Decision Tree

from sklearn.tree import DecisionTreeClassifier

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

model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

prediction = model.predict([[6, 75]])

print("Prediction:", prediction[0])
print("Model Score:", model.score(X, y))
