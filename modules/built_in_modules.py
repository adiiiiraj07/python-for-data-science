# Python Built-in Modules

# 1. Math module
import math

number = 25

print("Square root:", math.sqrt(number))
print("Power:", math.pow(2, 3))
print("Factorial:", math.factorial(5))
print("Value of Pi:", math.pi)


# 2. Random module
import random

print("\nRandom number:", random.randint(1, 100))

fruits = ["Apple", "Banana", "Mango", "Orange"]

print("Random fruit:", random.choice(fruits))


# 3. Date and Time module
import datetime

today = datetime.date.today()

print("\nToday's date:", today)
print("Current year:", today.year)


# 4. Statistics module
import statistics

marks = [80, 85, 90, 75, 95]

print("\nMarks:", marks)
print("Mean:", statistics.mean(marks))
print("Median:", statistics.median(marks))


# 5. OS module
import os

print("\nCurrent working directory:")
print(os.getcwd())
