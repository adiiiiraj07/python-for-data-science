# Python Sets

# Creating a set
numbers = {10, 20, 30, 40, 50}

print("Numbers:", numbers)

# Adding an element
numbers.add(60)
print("After adding:", numbers)

# Removing an element
numbers.remove(20)
print("After removing:", numbers)

# Checking an element
if 30 in numbers:
    print("30 is available")

# Looping through a set
print("All numbers:")
for number in numbers:
    print(number)

# Finding the length
print("Total elements:", len(numbers))

# Duplicate values are automatically removed
values = {10, 20, 20, 30, 30, 40}
print("Set without duplicates:", values)

# Set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print("Union:", a.union(b))
print("Intersection:", a.intersection(b))
print("Difference:", a.difference(b))
