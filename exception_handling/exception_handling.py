# Python Exception Handling

# Handling division by zero
try:
    a = 10
    b = 0
    result = a / b
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

# Handling invalid input
try:
    number = int("abc")
    print("Number:", number)

except ValueError:
    print("Error: Invalid number!")

# Using multiple except blocks
try:
    numbers = [10, 20, 30]
    print(numbers[5])

except IndexError:
    print("Error: List index is out of range!")

except Exception as e:
    print("An error occurred:", e)

# Using finally
try:
    print("Learning Python Exception Handling")

except Exception as e:
    print("Error:", e)

finally:
    print("Program execution completed!")

# Using else
try:
    number = 20
    result = number / 2

except ZeroDivisionError:
    print("Cannot divide by zero!")

else:
    print("Division result:", result)
