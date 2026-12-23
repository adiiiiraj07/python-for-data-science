# NumPy - Array Basics

import numpy as np

# 1. Creating a NumPy array
numbers = np.array([10, 20, 30, 40, 50])
print("Array:", numbers)

# 2. Creating arrays with different dimensions
one_dimensional = np.array([1, 2, 3])
two_dimensional = np.array([[1, 2], [3, 4]])

print("1D Array:", one_dimensional)
print("2D Array:\n", two_dimensional)

# 3. Array properties
print("Shape:", two_dimensional.shape)
print("Dimensions:", two_dimensional.ndim)
print("Size:", two_dimensional.size)
print("Data type:", numbers.dtype)

# 4. Creating special arrays
zeros = np.zeros((2, 3))
ones = np.ones((2, 2))
sequence = np.arange(1, 11)

print("Zeros:\n", zeros)
print("Ones:\n", ones)
print("Sequence:", sequence)

# 5. Accessing array elements
print("First element:", numbers[0])
print("Last element:", numbers[-1])

# 6. Array slicing
print("First three elements:", numbers[:3])

# 7. Reshaping an array
reshaped = np.arange(1, 7).reshape(2, 3)
print("Reshaped Array:\n", reshaped)
