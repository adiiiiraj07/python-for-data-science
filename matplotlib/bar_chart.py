# Matplotlib - Bar Chart

import matplotlib.pyplot as plt

# Sample data
subjects = ["Python", "SQL", "Statistics", "Excel", "R"]
marks = [90, 85, 88, 92, 80]

# Creating a bar chart
plt.bar(subjects, marks)

# Adding title and labels
plt.title("Subject-wise Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")

# Setting Y-axis range
plt.ylim(0, 100)

# Displaying grid
plt.grid(axis="y")

# Displaying the chart
plt.show()
