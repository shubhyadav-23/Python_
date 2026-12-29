# Take 3 int inputs from user and check and print the result.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a == b and b == c:
    print("All are equal")
elif (a == b) or (b == c) or (a == c):
    print("Any of two are equal")
else:
    print("No numbers are equal")

#Accept the gender from the user as char and print the respective greeting message Ex - Good Morning Sir (on the basis of gender)
gender = input("Enter your gender (M/F): ")

if gender == 'M' or gender == "m":
    print("Good Morning Sir")
elif gender == 'F' or gender == "f":
    print("Good Morning Ma'am")
else:
    print("Invalid gender input")

#
num = int(input("Tell your number"))

if num % 2== 0:
    print("Even number")    
else:
    print("Odd number") 

 #
year = int(input("Enter year: "))
if year % 100 == 0 and year % 400 == 0:
    print("leap year")
    ''


