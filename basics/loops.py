# Python Loops

# 1. For Loop
print("For Loop")

for i in range(1, 6):
    print(i)


# 2. While Loop
print("\nWhile Loop")

count = 1

while count <= 5:
    print(count)
    count += 1


# 3. Break Statement
print("\nBreak Statement")

for i in range(1, 10):
    if i == 5:
        break
    print(i)


# 4. Continue Statement
print("\nContinue Statement")

for i in range(1, 6):
    if i == 3:
        continue
    print(i)


# 5. Multiplication Table
print("\nMultiplication Table")

number = 5

for i in range(1, 11):
    print(number, "x", i, "=", number * i)
