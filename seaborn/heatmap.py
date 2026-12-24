# Seaborn - Heatmap

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Creating sample dataset
data = {
    "Math": [85, 90, 75, 80, 95],
    "Science": [80, 85, 70, 75, 90],
    "English": [75, 80, 85, 70, 88]
}

df = pd.DataFrame(data)

# Calculating correlation
correlation = df.corr()

# Creating heatmap
sns.heatmap(correlation, annot=True, cmap="coolwarm")

plt.title("Subject Marks Correlation")
plt.show()
