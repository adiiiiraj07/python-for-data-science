# Python File Handling

# Writing to a file
with open("student.txt", "w") as file:
    file.write("Name: Adityaraj\n")
    file.write("Course: Data Science\n")
    file.write("College: R. A. Podar College\n")

print("Data written successfully!")

# Reading from a file
with open("student.txt", "r") as file:
    content = file.read()

print("\nFile Content:")
print(content)

# Appending data to a file
with open("student.txt", "a") as file:
    file.write("Learning: Python Programming\n")

print("Data added successfully!")

# Reading updated content
with open("student.txt", "r") as file:
    print("\nUpdated File Content:")
    print(file.read())

# Checking whether a file exists
import os

if os.path.exists("student.txt"):
    print("File exists!")
else:
    print("File does not exist!")

# Displaying file size
if os.path.exists("student.txt"):
    print("File size:", os.path.getsize("student.txt"), "bytes")
