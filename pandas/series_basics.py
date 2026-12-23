# Pandas - Series Basics

import pandas as pd

# 1. Creating a Series
numbers = pd.Series([10, 20, 30, 40, 50])

print("Series:")
print(numbers)

# 2. Creating a Series with custom index
marks = pd.Series(
    [85, 90, 78, 95],
    index=["Maths", "Python", "Statistics", "English"]
)

print("\nStudent Marks:")
print(marks)

# 3. Accessing elements
print("\nMaths Marks:", marks["Maths"])
print("Python Marks:", marks["Python"])

# 4. Series properties
print("\nValues:", marks.values)
print("Index:", marks.index)
print("Data Type:", marks.dtype)
print("Size:", marks.size)

# 5. Basic calculations
print("\nTotal Marks:", marks.sum())
print("Average Marks:", marks.mean())
print("Highest Marks:", marks.max())
print("Lowest Marks:", marks.min())

# 6. Filtering data
print("\nMarks greater than 80:")
print(marks[marks > 80])

# 7. Updating values
marks["Maths"] = 92

print("\nUpdated Marks:")
print(marks)

# 8. Adding a new element
marks["Data Science"] = 88

print("\nAfter Adding Subject:")
print(marks)
