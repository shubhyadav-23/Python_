#WHILE LOOP

# n = int(input("Enter the number :-"))

# while n > 0:
#       print(n%10)
#       n = n //10  

#SUM OF ALL THE DIGITS
# n = int(input("Enter the number :-"))
# sum = 0
# while n > 0:
#     sum += n % 10
#     n = n // 10
# print("Sum of all digits:", sum)

#Print the number in reverse order
# n = int(input("Enter the number :-"))
# while n > 0:
#     print(n % 10, end="")
#     n = n // 10

# n = 629

# rev = 0 

# while n > 0:
#     rev = rev * 10 + n % 10
#     n = n // 10
# print("Reverse of the number:", rev)

# copy = 629
# if copy == rev:
#     print("The number is palindrome")
# else:
#     print("The number is not palindrome")

#Strong number
# n = int(input("Enter the number :-"))
# sum = 0
# while n > 0:
#     z = n % 10
#     fact = 1
#     for i in range(1, z + 1):
#         fact *= i
#     sum += fact
#     n //= 10
# import copy
# copy = n
# if sum == copy:
#     print("The number is a strong number")
# else:
#     print("The number is not a strong number")

#find the digits that are prime numbers
# n = int(input("Enter the number :-"))


#find the all prime number in range in a range from 1 to n
# n = int(input("Enter the number :-")) 
# for j in range(2,n+1):
#     n = j
#     for i in range(2, n//2+1):
#         if n % i == 0:
#             break
#     else:
#         print(n)

# srong number in a range
# a=int(input("tell your range:- "))
# for j in range(1,a+1):
#     n = j
#     copy = n 
#     sum = 0
#     while n > 0:
#         z = n % 10
#         fact = 1
#         for i in range(1, z + 1):
#             fact *= i
#         sum += fact
#         n //= 10
#     if sum == copy:
#         print(copy, "is a strong number")

