# Seaborn - Bar Plot

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Creating sample dataset
data = {
    "Department": ["IT", "HR", "Finance", "IT", "HR", "Finance"],
    "Salary": [35000, 25000, 40000, 45000, 30000, 50000]
}

df = pd.DataFrame(data)

print("Employee Dataset:")
print(df)

# Creating bar plot
sns.barplot(
    data=df,
    x="Department",
    y="Salary",
    errorbar=None
)

# Adding title and labels
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

plt.show()
