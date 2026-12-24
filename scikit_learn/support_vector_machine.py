# Scikit-learn - Support Vector Machine

from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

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

model = make_pipeline(
    StandardScaler(),
    SVC(kernel="linear")
)

model.fit(X, y)

prediction = model.predict([[6, 75]])

print("Prediction:", prediction[0])
print("Model Score:", model.score(X, y))
