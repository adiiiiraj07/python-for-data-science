# Python String Operations

# Creating a string
name = "Adityaraj Sah"

print("Name:", name)

# Accessing characters
print("First character:", name[0])
print("Last character:", name[-1])

# String length
print("Length:", len(name))

# Changing case
print("Uppercase:", name.upper())
print("Lowercase:", name.lower())
print("Title case:", name.title())

# Removing extra spaces
text = "  Python for Data Science  "
print("Original:", text)
print("After stripping:", text.strip())

# Replacing text
message = "I am learning Java"
print("After replacing:", message.replace("Java", "Python"))

# Splitting a string
sentence = "Python is useful for Data Science"
words = sentence.split()
print("Words:", words)

# Joining strings
joined_text = " ".join(words)
print("Joined text:", joined_text)

# Checking string content
print("Starts with Python:", sentence.startswith("Python"))
print("Contains Data:", "Data" in sentence)

# String slicing
print("First six characters:", name[0:6])

# String formatting
course = "Data Science"
print(f"My name is {name} and I study {course}.")
