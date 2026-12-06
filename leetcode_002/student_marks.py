# Program to calculate total and average marks

mark1 = int(input("Enter first subject marks: "))
mark2 = int(input("Enter second subject marks: "))
mark3 = int(input("Enter third subject marks: "))

total = mark1 + mark2 + mark3
average = total / 3

print("Total marks:", total)
print("Average marks:", average)