# Seaborn - Regression Plot

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6, 7],
    "Marks": [40, 45, 55, 60, 65, 75, 85]
}

df = pd.DataFrame(data)

sns.regplot(
    data=df,
    x="Study_Hours",
    y="Marks"
)

plt.title("Study Hours vs Marks")
plt.show()
