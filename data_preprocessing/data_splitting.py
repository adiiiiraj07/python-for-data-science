# Data Preprocessing - Data Splitting

from sklearn.model_selection import train_test_split

# Sample features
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

# Target variable
y = [0, 0, 0, 0, 1, 1, 1, 1]

# Splitting dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

print("Training Features:")
print(X_train)

print("\nTesting Features:")
print(X_test)

print("\nTraining Labels:")
print(y_train)

print("\nTesting Labels:")
print(y_test)

print("\nTraining Size:", len(X_train))
print("Testing Size:", len(X_test))
