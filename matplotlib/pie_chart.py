# Matplotlib - Pie Chart

import matplotlib.pyplot as plt

# Sample data
subjects = ["Python", "SQL", "Statistics", "Excel", "R"]
study_hours = [5, 3, 4, 2, 1]

# Creating a pie chart
plt.pie(
    study_hours,
    labels=subjects,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Study Time Distribution")
plt.show()
