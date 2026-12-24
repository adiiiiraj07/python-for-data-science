# Seaborn - Count Plot

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "Department": [
        "IT", "HR", "Finance",
        "IT", "HR", "IT",
        "Finance", "HR"
    ]
}

df = pd.DataFrame(data)

sns.countplot(data=df, x="Department")

plt.title("Employee Count by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")

plt.show()
