# Scikit-learn - Train Test Split

from sklearn.model_selection import train_test_split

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

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

print("Training Features:", X_train)
print("Testing Features:", X_test)
print("Training Labels:", y_train)
print("Testing Labels:", y_test)

print("Training Size:", len(X_train))
print("Testing Size:", len(X_test))
