# Seaborn - Box Plot

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "Department": ["IT", "HR", "Finance", "IT", "HR", "Finance"],
    "Salary": [35000, 25000, 40000, 45000, 30000, 50000]
}

df = pd.DataFrame(data)

sns.boxplot(data=df, x="Department", y="Salary")

plt.title("Salary Distribution by Department")
plt.show()
