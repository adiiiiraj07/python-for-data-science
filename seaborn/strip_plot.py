# Seaborn - Strip Plot

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "Department": ["IT", "IT", "IT", "HR", "HR", "HR"],
    "Salary": [35000, 45000, 40000, 25000, 30000, 28000]
}

df = pd.DataFrame(data)

sns.stripplot(
    data=df,
    x="Department",
    y="Salary",
    jitter=True
)

plt.title("Salary Distribution by Department")
plt.show()
