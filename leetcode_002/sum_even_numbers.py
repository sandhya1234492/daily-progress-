# Program to find the sum of even numbers in a list

numbers = [10, 15, 20, 25, 30, 35, 40]

total = 0

for num in numbers:
    if num % 2 == 0:
        total = total + num

print("Sum of even numbers:", total)