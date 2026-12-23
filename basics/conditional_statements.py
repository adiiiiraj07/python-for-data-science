# Python Conditional Statements

# Example 1: Positive, Negative or Zero

number = 15

if number > 0:
    print("The number is positive.")

elif number < 0:
    print("The number is negative.")

else:
    print("The number is zero.")


# Example 2: Even or Odd

number = 10

if number % 2 == 0:
    print("The number is even.")

else:
    print("The number is odd.")


# Example 3: Student Grade Calculator

marks = 85

if marks >= 90:
    print("Grade: A+")

elif marks >= 80:
    print("Grade: A")

elif marks >= 70:
    print("Grade: B")

elif marks >= 60:
    print("Grade: C")

else:
    print("Grade: Needs Improvement")
