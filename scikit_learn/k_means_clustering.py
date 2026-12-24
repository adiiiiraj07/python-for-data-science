# Scikit-learn - K-Means Clustering

import numpy as np
from sklearn.cluster import KMeans

X = np.array([
    [20, 20000],
    [25, 25000],
    [30, 30000],
    [35, 40000],
    [40, 60000],
    [45, 65000],
    [50, 80000],
    [55, 90000]
])

model = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

model.fit(X)

print("Cluster Labels:", model.labels_)
print("Cluster Centers:")
print(model.cluster_centers_)

print("Inertia:", model.inertia_)
