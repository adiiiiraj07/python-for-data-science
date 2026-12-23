# Matplotlib - Histogram

import matplotlib.pyplot as plt

# Sample marks
marks = [45, 55, 60, 65, 70, 72, 75, 80, 82, 85,
         88, 90, 92, 95, 78, 68, 73, 81, 87, 94]

# Creating a histogram
plt.hist(marks, bins=5, edgecolor="black")

# Adding title and labels
plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Number of Students")

plt.grid(axis="y")
plt.show()
