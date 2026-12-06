# Program to check vowel or consonant

letter = input("Enter a letter: ")

if letter.lower() in "aeiou" and len(letter) == 1:
    print("It is a vowel")
elif letter.isalpha() and len(letter) == 1:
    print("It is a consonant")
else:
    print("Please enter a single alphabet")