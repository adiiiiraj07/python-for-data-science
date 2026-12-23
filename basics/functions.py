# Python Functions

# 1. Simple Function
def greet():
    print("Hello! Welcome to Python.")

greet()


# 2. Function with Parameters
def introduce(name):
    print("My name is", name)

introduce("Adityaraj")


# 3. Function with Return Value
def add(a, b):
    return a + b

result = add(10, 20)
print("Addition:", result)


# 4. Function to Calculate Square
def square(number):
    return number * number

print("Square:", square(5))


# 5. Function to Check Even or Odd
def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

print("Number is:", check_even_odd(15))
