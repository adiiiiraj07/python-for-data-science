# Scikit-learn - Cross Validation

from sklearn.datasets import load_iris
from sklearn.model_selection import cross_val_score
from sklearn.ensemble import RandomForestClassifier

# Loading sample dataset
iris = load_iris()

X = iris.data
y = iris.target

# Creating model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Performing 5-fold cross validation
scores = cross_val_score(
    model,
    X,
    y,
    cv=5
)

print("Cross Validation Scores:", scores)
print("Average Accuracy:", scores.mean())
