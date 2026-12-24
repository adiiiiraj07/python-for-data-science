# Seaborn - KDE Plot

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "Marks": [45, 50, 55, 60, 65, 70, 75, 80, 85, 90]
}

df = pd.DataFrame(data)

sns.kdeplot(
    data=df,
    x="Marks",
    fill=True
)

plt.title("Distribution of Student Marks")
plt.show()
