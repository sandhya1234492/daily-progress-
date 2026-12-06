# Program to count the frequency of each character

text = input("Enter a word: ")

frequency = {}

for char in text:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1

print("Character frequency:")

for char, count in frequency.items():
    print(char, ":", count)