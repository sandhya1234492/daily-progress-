# Program to find duplicate elements in a list

numbers = [10, 20, 30, 20, 40, 50, 30]

duplicates = []

for num in numbers:
    if numbers.count(num) > 1 and num not in duplicates:
        duplicates.append(num)

print("Duplicate elements:", duplicates)