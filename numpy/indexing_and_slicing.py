# NumPy - Indexing, Slicing and Filtering

import numpy as np

# 1. Creating an array
numbers = np.array([10, 20, 30, 40, 50, 60, 70])

print("Original Array:", numbers)

# 2. Indexing
print("First element:", numbers[0])
print("Third element:", numbers[2])
print("Last element:", numbers[-1])

# 3. Slicing
print("First three elements:", numbers[:3])
print("Elements from index 2 to 5:", numbers[2:5])
print("Every second element:", numbers[::2])

# 4. Updating elements
numbers[0] = 100
print("After updating:", numbers)

# 5. Boolean filtering
print("Numbers greater than 30:", numbers[numbers > 30])

# 6. Filtering even numbers
even_numbers = numbers[numbers % 2 == 0]
print("Even numbers:", even_numbers)

# 7. Two-dimensional array
matrix = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print("\nOriginal Matrix:\n", matrix)

# 8. Accessing matrix elements
print("Element at row 1, column 2:", matrix[1, 2])

# 9. Accessing rows and columns
print("First row:", matrix[0, :])
print("Second column:", matrix[:, 1])

# 10. Matrix slicing
print("First two rows:\n", matrix[:2, :])
