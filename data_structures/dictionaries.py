# Python Dictionaries

# Creating a dictionary
student = {
    "name": "Adityaraj",
    "age": 20,
    "course": "Data Science",
    "cgpa": 10.0
}

print("Student Details:", student)

# Accessing values
print("Name:", student["name"])
print("Course:", student["course"])

# Using get()
print("Age:", student.get("age"))

# Adding a new item
student["city"] = "Mumbai"
print("After adding:", student)

# Updating a value
student["age"] = 21
print("After updating:", student)

# Removing an item
student.pop("city")
print("After removing:", student)

# Displaying all keys
print("Keys:", student.keys())

# Displaying all values
print("Values:", student.values())

# Looping through a dictionary
print("Student information:")
for key, value in student.items():
    print(key, ":", value)

# Checking whether a key exists
if "name" in student:
    print("Name is available")
