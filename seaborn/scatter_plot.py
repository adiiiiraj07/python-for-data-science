# Seaborn - Scatter Plot

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Creating sample dataset
data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6, 7, 8],
    "Marks": [40, 45, 55, 60, 65, 75, 85, 95],
    "Subject": [
        "Maths", "Maths", "Python", "Python",
        "SQL", "SQL", "Statistics", "Statistics"
    ]
}

df = pd.DataFrame(data)

# Displaying dataset
print("Student Performance:")
print(df)

# Creating scatter plot
sns.scatterplot(
    data=df,
    x="Study_Hours",
    y="Marks",
    hue="Subject",
    s=100
)

# Adding title and labels
plt.title("Study Hours vs Student Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

plt.grid(True)
plt.show()
