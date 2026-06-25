# 1
numbers = []

while True:
    num = int(input("Enter a number: "))

    if num in numbers:
        print("Duplicate number found!")
        break

    numbers.append(num)

# 2
n = int(input("Enter a positive integer: "))

fact = 1
i = 1

while i <= n:
    fact = fact * i
    i += 1

print("Factorial =", fact)

# 3
n = int(input("Enter a number: "))

sum = 0
i = 1

while i <= n:
    sum += i
    i += 1

print("Sum =", sum)

# 4
numbers = [10, 5, 10, 20, 10, 30]

count = 0
i = 0

while i < len(numbers):
    if numbers[i] == 10:
        count += 1
    i += 1

print("10 appears", count, "times")

# 5
sentence = input("Enter a sentence: ")

vowels = 0
consonants = 0
i = 0

while i < len(sentence):
    ch = sentence[i].lower()

    if ch.isalpha():
        if ch in "aeiou":
            vowels += 1
        else:
            consonants += 1

    i += 1

print("Vowels =", vowels)
print("Consonants =", consonants)

# 6
num = abs(int(input("Enter an integer: ")))

count = 0

while num > 0:
    count += 1
    num //= 10

print("Total digits =", count)

# 7
n = int(input("Enter a number: "))

while n != 1:
    print(n, end=", ")

    if n % 2 == 0:
        n = n // 2
    else:
        n = n * 3 + 1

print(1)

# 8
ch = ord('A')

while ch <= ord('Z'):
    print(chr(ch), end=" ")
    ch += 1

# 9
start = int(input("Enter start: "))
end = int(input("Enter end: "))

while start <= end:
    print(start)
    start += 1

# 10
num = 49

while num >= 1:
    print(num)
    num -= 2

# 11
num = 7

while num <= 100:
    print(num)
    num += 7

# 12
total = 0

while True:
    num = int(input("Enter number: "))

    if num == 0:
        break

    total += num

print("Sum =", total)

# 13
while True:
    age = int(input("Enter age: "))

    if 0 <= age <= 120:
        print("Valid age")
        break

    print("Invalid age")

# 14
total = 0
count = 0

while True:
    score = int(input("Enter score (-1 to stop): "))

    if score == -1:
        break

    total += score
    count += 1

print("Average =", total / count)


password="secret123"
attempts=0

while attempts < 3:
    user = input("Enter password: ")

    if user == password:
        print("Access Granted")
        break

    attempts += 1

if attempts == 3:
    print("Access Denied")

# 16
num = int(input("Enter a number: "))

reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num //= 10

print("Reversed Number =", reverse)

# 17
n = int(input("Enter number of terms: "))

a = 0
b = 1
count = 0

while count < n:
    print(a, end=" ")
    c = a + b
    a = b
    b = c
    count += 1

# 18
text = input("Enter a string: ")

result = ""
i = 0

while i < len(text):
    if text[i].lower() not in "aeiou":
        result += text[i]
    i += 1

print(result)

# 19
text = input("Enter a string: ")

count = 0
i = 0

while i < len(text) - 1:
    if text[i:i+2] == "hi":
        count += 1
    i += 1

print("Count =", count)

# 20
numbers = [12, 25, 7, 30, 18, 40, 55, 9]

i = 0

while i < len(numbers):
    if numbers[i] % 5 == 0:
        print(numbers[i])
    i += 1

# 21
text = input("Enter a string: ")

i = 0
result = ""

while i < len(text):
    if text[i].islower():
        result += text[i].upper()
    elif text[i].isupper():
        result += text[i].lower()
    else:
        result += text[i]

    i += 1

print(result)

# 22
# Answer:
# The inner loop runs completely for every increment of i.
# If j runs from 1 to 3, then j runs 3 times for each value of i.

# 23
# Answer:
# Variable j was not reset inside the outer loop.
# After the first iteration j already reached its limit,
# so the inner loop did not run again.

# 24
# Answer:
# 5
# Because 5² = 25 which is greater than 20.

# 25
# Answer:
# No, -1 is not added to the total because it stops the loop.
# Final total = 11

# 26
x = 5

while x > 0:
    print("loop")
    x -= 1

# loop prints 5 times
# Final value of x = 0

# 27
# Answer:
# x evaluates to False when x becomes 0.

# 28
# Answer:
# Fibonacci Sequence

# 29
def count_letters(text):
    upper = 0
    lower = 0

    i = 0

    while i < len(text):
        if text[i].isupper():
            upper += 1
        elif text[i].islower():
            lower += 1

        i += 1

    print("No. of upper case characters :", upper)
    print("No. of lower case characters :", lower)

count_letters("The quick Brow Fox")

# 30
choice = 0

while choice != 4:

    print("1. Add two numbers")
    print("2. Subtract two numbers")
    print("3. Multiply two numbers")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Result =", a + b)

    elif choice == 2:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Result =", a - b)

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Result =", a * b)


# 31
positive = 0
negative = 0

while True:
    num = int(input("Enter a number: "))

    if num == 0:
        break

    if num > 0:
        positive += 1
    else:
        negative += 1

print("Positive Numbers =", positive)
print("Negative Numbers =", negative)

# 32
start = int(input("Enter start number: "))
end = int(input("Enter end number: "))

while start <= end:

    if start > 1:
        divisor = 2
        prime = True

        while divisor < start:
            if start % divisor == 0:
                prime = False
                break
            divisor += 1

        if prime:
            print(start)

    start += 1

# 33
numbers = [12, 40, 21, 31, 10, 7, 5]

i = 0

while i < len(numbers):
    if numbers[i] < 20:
        print(numbers[i])
    i += 1

# 34
numbers = [45, 60, 12, 75, 30, 55, 8, 90]

i = 0

while i < len(numbers):
    if numbers[i] > 50:
        numbers[i] = 0
    i += 1

print(numbers)

# 35
numbers = [15, 25, 30, 45, 60, 12, 90, 7]

count = 0
i = 0

while i < len(numbers):
    if numbers[i] % 3 == 0 and numbers[i] % 5 == 0:
        count += 1
    i += 1

print("Count =", count)

# 36
numbers = [10, 15, 25, 30, 45]

i = 0
sorted_list = True

while i < len(numbers) - 1:
    if numbers[i] > numbers[i + 1]:
        sorted_list = False
        break
    i += 1

if sorted_list:
    print("Sorted")
else:
    print("Not Sorted")

# 37
ch = ord('a')

while ch <= ord('z'):
    print(chr(ch), end=" ")
    ch += 1

# 38
pages = [45, 30, 50, 40]

i = 0

while i < len(pages):
    print("Chapter", i + 1, "has", pages[i], "pages")
    i += 1

# 39
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

i = 0

while i < len(list1):
    if list1[i] in list2:
        print(list1[i])
    i += 1

# 40
tables = [2, 4, 6, 7, 8]

i = 0

while i < len(tables):

    j = 1

    while j <= 10:
        print(tables[i], "x", j, "=", tables[i] * j)
        j += 1

    print()
    i += 1

# 41
numbers = [10, 20, 30, 40, 20]

i = 0
duplicate = False

while i < len(numbers):

    j = i + 1

    while j < len(numbers):
        if numbers[i] == numbers[j]:
            duplicate = True
            break
        j += 1

    if duplicate:
        break

    i += 1

if duplicate:
    print("Has Duplicates")
else:
    print("No Duplicates")
