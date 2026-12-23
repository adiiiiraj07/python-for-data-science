# Python Lists

# Creating a list
fruits = ["Apple", "Banana", "Mango", "Orange"]

print("Fruits:", fruits)

# Accessing list elements
print("First fruit:", fruits[0])
print("Second fruit:", fruits[1])

# Adding elements
fruits.append("Grapes")
print("After adding:", fruits)

# Removing elements
fruits.remove("Banana")
print("After removing:", fruits)

# Updating an element
fruits[0] = "Watermelon"
print("After updating:", fruits)

# Finding the length
print("Total fruits:", len(fruits))

# Looping through a list
print("All fruits:")
for fruit in fruits:
    print(fruit)

# Checking an element
if "Mango" in fruits:
    print("Mango is available")
else:
    print("Mango is not available")
