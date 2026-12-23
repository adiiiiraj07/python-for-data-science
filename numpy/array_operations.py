# NumPy - Array Operations

import numpy as np

# Creating arrays
a = np.array([10, 20, 30, 40, 50])
b = np.array([1, 2, 3, 4, 5])

print("Array A:", a)
print("Array B:", b)

# 1. Addition
print("Addition:", a + b)

# 2. Subtraction
print("Subtraction:", a - b)

# 3. Multiplication
print("Multiplication:", a * b)

# 4. Division
print("Division:", a / b)

# 5. Power
print("Power:", a ** 2)

# 6. Sum and Average
print("Sum:", np.sum(a))
print("Mean:", np.mean(a))

# 7. Minimum and Maximum
print("Minimum:", np.min(a))
print("Maximum:", np.max(a))

# 8. Sorting
numbers = np.array([50, 10, 40, 20, 30])
print("Sorted Array:", np.sort(numbers))

# 9. Comparison
print("Greater than 25:", a > 25)

# 10. Matrix operations
matrix = np.array([[1, 2], [3, 4]])
print("Matrix:\n", matrix)
print("Transpose:\n", matrix.T)
print("Matrix Sum:", np.sum(matrix))
