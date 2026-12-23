# Python Tuples

# Creating a tuple
fruits = ("Apple", "Banana", "Mango", "Orange")

print("Fruits:", fruits)

# Accessing tuple elements
print("First fruit:", fruits[0])
print("Second fruit:", fruits[1])

# Finding tuple length
print("Total fruits:", len(fruits))

# Looping through a tuple
print("All fruits:")
for fruit in fruits:
    print(fruit)

# Checking an element
if "Mango" in fruits:
    print("Mango is available")

# Tuple with different data types
student = ("Adityaraj", 20, "Data Science", 10.0)

print("Student details:", student)

# Tuple unpacking
name, age, course, cgpa = student

print("Name:", name)
print("Age:", age)
print("Course:", course)
print("CGPA:", cgpa)
