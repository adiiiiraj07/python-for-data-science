# Matplotlib - Line Plot

import matplotlib.pyplot as plt

# Sample data
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [100, 150, 130, 180, 200, 250]

# Creating a line plot
plt.plot(months, sales, marker="o")

# Adding title and labels
plt.title("Monthly Sales Report")
plt.xlabel("Months")
plt.ylabel("Sales")

# Displaying grid
plt.grid(True)

# Displaying the plot
plt.show()
