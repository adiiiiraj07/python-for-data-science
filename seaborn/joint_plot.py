# Seaborn - Joint Plot

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6, 7, 8],
    "Marks": [35, 40, 50, 55, 65, 70, 80, 90]
}

df = pd.DataFrame(data)

sns.jointplot(
    data=df,
    x="Study_Hours",
    y="Marks",
    kind="scatter"
)

plt.show()
