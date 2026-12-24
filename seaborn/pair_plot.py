# Seaborn - Pair Plot

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "Math": [85, 90, 75, 80, 95],
    "Science": [80, 85, 70, 75, 90],
    "English": [75, 80, 85, 70, 88]
}

df = pd.DataFrame(data)

sns.pairplot(df)

plt.show()
