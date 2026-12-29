#1] Add Two Numbers:---
'''
# def add(n1, n2):
#     sum = n1 + n2
#     print("Sum =", sum)

# n1 = int(input("Enter first number: "))
# n2 = int(input("Enter second number: "))
# add(n1, n2)
'''

#2] Check Even or Odd:---
'''
# def even_odd(n):
#     if n % 2 == 0:
#         print("Even")
#     else:
#         print("Odd")

# n = int(input("Enter a number: "))
# even_odd(n)
'''

#3] Find Square:---
'''
# def square(n):
#     sum = n * n
#     print("sum =", sum)

# n = int(input("Enter your number:- "))
# square(n)
'''

#4] Find Maximum:---
'''
# def maximum(n1,n2):
#     if n1 > n2:
#         print(n1)
#     else:
#         n2 > n1
#         print(n2)

# n1 = int(input("Enter a number:- "))
# n2 = int(input("Enter a number:- "))
# maximum(n1,n2)
'''

#5] Check Number:---
'''
# def check_number(n):
#     if n > 0:
#         print("positive")
#     elif n < 0:
#         print("negative")
#     else:
#         print('Zero')
# n = int(input("Enter a number:- "))
# check_number(n)
'''

#6] Calculate Simple Interest:---
'''
# def simple_interest(P,R,T):
#     sum = (P * R * T) / 100
#     print(sum)

# P = float(input("p :- "))
# R = float(input("r :- "))
# T = float(input("t :- "))
# simple_interest(P,R,T)
'''

#7] Find Cube:---
'''
# def cube(n):
#     sum = n * n * n 
#     print (sum)

# n = int(input("enter no:- "))
# cube(n)
'''

#8] Check Voting Eligibility:---
'''
# def eligible(n):
#     if n >= 18:
#         print('eligible')
#     else:
#         print('not eligible')
# n = int(input("enter your age:- "))
# eligible(n)
'''

#9] Find Factorial:---
'''
# def factorial(n):
#     fact = 1
#     for i in range(1,n+1):
#         fact = fact * i 
#     print("Factorial =",fact)

# n = int(input("enter a no:- "))
# factorial(n)
'''

#10] Count Digits:---
'''
def count_digits(n):
    count = 0

    if n < 0:
        n = -n

    if n == 0:
        count = 1

    while n > 0:
        count += 1
        n = n // 10

    print("Total digits =", count)

n = int(input("Enter a number: "))
count_digits(n)
'''

#11] Find the Largest of Three Numbers:----
'''
def largest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

print("Largest number is:", largest(a, b, c))
'''

#12] Check Prime Number :---
'''
def prime(n):
    if n <= 1:
        return "Not Prime"
    for i in range(2, n):
        if n % i == 0:
            return "Not Prime"
    return "Prime"

num = int(input("Enter a number: "))
print(prime(num))
'''

#13] Sum of Digit:---
'''
def sum(n):
    total = 0
    if n < 0:
        n = -n
    while n > 0:
        digit = n % 10
        total = total + digit
        n = n // 10
    return total

num = int(input("Enter a number: "))
print("Sum of no.:", sum(num))
'''

#14] Reverse a number:---
'''
def rev(n):
    rev = 0
    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n = n // 10
    return rev

num = int(input("Enter a number: "))
print("Reverse number:", rev(num))
'''    





























