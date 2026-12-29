"""
# 1  Take an integer N as input and print its multiplication table
# from 1 to 10 using a while loop.

# Example:
# Input: 7
# Output:
# 7 x 1 = 7
# 7 x 2 = 14
# 7 x 3 = 21
# 7 x 4 = 28
# 7 x 5 = 35
# 7 x 6 = 42
# 7 x 7 = 49
# 7 x 8 = 56
# 7 x 9 = 63
# 7 x 10 = 70
"""

# n = int(input("enter a number: "))
# i = 1

# while i<= 10:
#     print(f"{n}* {i} = {n*i}")
#     i+= 1

"""
# 2 Take an integer N as input and calculate its factorial.
# The factorial of N is the product of all integers from 1 to N.
# Factorial of 0 is 1. If N is negative, print
# "Factorial is not defined for negative numbers".

# Example:
# Input: 5
# Output: 120
# (Explanation: 1 * 2 * 3 * 4 * 5 = 120)
"""


# n = int(input("enter a number :"))
# if n<0:
#     print("fact is not defined")
# else:
#     fact = 1
#     i = 1
#     while i<=n:
#         fact*= i
#         i+= 1
#     print(fact)

"""
# 3 Take an integer N as input and calculate the product of all
# odd numbers from 1 to N.

# Example:
# Input: 7
# Output: 105
# (Explanation: 1 * 3 * 5 * 7 = 105)
"""

# n = int(input(" enter a number "))
# product = 1
# i =1

# while i<=n:
#     if i % 2 != 0: 
#         product *= i
#     i += 1
    
# print(product)

"""
# 4 Take an integer N as input and print its multiplication table
# from 1 to 10 using a while loop.
# Stop the loop as soon as the result becomes greater than 50
# (use break).

# Example:
# Input: 7
# Output:
# 7 x 1 = 7
# 7 x 2 = 14
# 7 x 3 = 21
# 7 x 4 = 28
# 7 x 5 = 35
# 7 x 6 = 42
# 7 x 7 = 49
# (Explanation: 7 x 8 = 56 is greater than 50, so the loop stops)

"""


# n = int(input(" enter a number :"))
# i = 1

# while i<=10:
#     result = n*i
    
#     if result> 50:
#         break
    
#     print(f"{n}*{i} = {result}")
#     i += 1

"""""
# 5 Keep taking integers as input from the user and keep adding
# them. Stop when the user enters 0 and print the total sum.
# Do not include 0 in the sum.

# Example:
# Input: 5, 3, 2, 0
# Output: 10
# (Explanation: 5 + 3 + 2 = 10, loop stops at 0)

"""

"""    
# 6 Take a string as input and count how many vowels (a, e, i, o, u)
# are present in it.
# Count both uppercase and lowercase vowels.
# Use a while loop and an index to access each character.

# Example:
# Input: "This is Sheryians"
# Output: 5

"""

# s = input(" Enter a string :")
# count = 0
# i =0

# while i< len(s):
#     if s[i] in "aeiou":
#         count += 1
#     i+= 1
    
# print(count)

"""
# 7 Take two integers N and D as input. Count how many times the
# digit D appears in N.

# Example:
# Input: N = 15251, D = 5
# Output: 2
# (Explanation: digit 5 appears 2 times)
"""


# n = int(input(" enter N:"))
# d = int(input("Enter D:"))
# count = 0

# while n>0:
#     digit = n%10
#     if digit == d:
#         count += 1
#     n = n//10
    
# print(count)

"""
# 8 Take an integer N as input and print the sum of its first digit
# and last digit.

# Example:
# Input: 4521
# Output: 5
# (Explanation: first digit (4) + last digit (1) = 5)
"""

# n = int(input("enter a number :"))

# f = n
# l = n% 10
# while f>= 10:
#     f = f// 10
    
# print(f + l)

"""
# 9 Take an integer N as input, reverse it, and print the sum of the
# original number and the reversed number.

# Example:
# Input: 123
# Output: 444
# (Explanation: reverse = 321, so 123 + 321 = 444)
"""



# n = int(input(" Enter a number :"))
# copy = n

# rev = 0

# while copy>0:
#     digit = copy% 10
#     rev = rev* 10 + digit
#     copy = copy// 10
# print( n + rev)

"""
# 10 Take an integer N as input and check whether it is an Armstrong
# number. A number is Armstrong if the sum of cubes of its digits
# is equal to the number itself (for 3-digit numbers).

# Example:
# Input: 153
# Output: Armstrong number
# (Explanation: 1^3 + 5^3 + 3^3 = 1 + 125 + 27 = 153)

# Input: 123
# Output: Not an Armstrong number
"""


# n = int(input(" Enter a number :"))
# temp = n
# total = 0 

# while temp>0:
#     digit = temp%10
#     total = total + digit * digit * digit
#     temp = temp // 10
    
# if total ==n:
#     print("Armstrong")
# else:
#     print("not armstrong")
 
"""
# 11 Digits in Increasing Order

# Take an integer N as input and check whether its digits are in
# strictly increasing order from left to right.

# Example:
# Input: 1357
# Output: Yes
# (Explanation: 1 < 3 < 5 < 7)

# Input: 1337
# Output: No

"""

# n = int(input("Enter a number:"))
# ans = "yes"

# while n>=10:
#     l = n% 10
#     b = (n//10) % 10
    
#     if b>= l:
#         ans = "no"
#     n = n//10

# print(ans)

"""
# Q12. Print Fibonacci Series up to N Terms
#
# Take an integer N as input and print the first N terms of the Fibonacci series.
# In Fibonacci series, each number is
# the sum of the previous two numbers (starts with 0, 1).
#
# Example:
# Input: 6
# Output:
# 0 1 1 2 3 5
"""

"""
# Q13. Find the Smallest Digit in a Number
#
# Take an integer N as input
# and find the smallest digit present in it.
#
# Example:
# Input: 64825
# Output: 2
"""
