#the problem is we cannot use this code multiple variables
#it can be only used for (a).
'''
# def palindrome(a): #a is the parameter
#     copy = a
#     rev = 0
#     while a > 0:
#         rev = rev * 10 + a % 10
#         a //= 10

#     if copy == rev:
#         print("palindrome number")
#     else:
#         print("not a palindrome")
# a = 121
# b = 235
# c = 781
# d = 525
# palindrome(a)
# palindrome(b)
# palindrome(c)
# palindrome(d)                
'''
#parameters and arguments:---

#you can have multiple arguments and parameters......
# def addition(a,b,c):
#     print(f"your 3 number sum is{a+b+c}")

# addition(12,12,12)

#Types of arguments/parameters

#1] Positional arguments/parameters

# def info(name,age,number,email):
#     print(f"your name is{name}")
#     print(f"your age is{age}")
#     print(f"your number is{number}")
#     print(f"your email is{email}")

#Situation 1 = you have to provide age before name

#you have default/KEYWORD ARGUMENTS


#situation 2=== you dont have  use defslit so 

#here you can use default parameters
# def info(name,age,email,number = None):
#     print(f"your name is{name}")
#     print(f"your age is{age}")
#     print(f"your number is{number}")
#     print(f"your email is{email}")

# info("SHUBH",23,"shubhyadav@gmail.com",741564)

#after default parameters you cannot write normal paramete |

"""
#parameters and arguements

#you can have multiple arguement and parameters


# def brother(name):
#     print(f"hello your name is {name}")
# brother("shubh")


# def addition(a,b,c):
#     print(f"your sum is {a+b+c}")
# addition(12,12,12)


#types of arguements/parameters

#1) positional arguements
# it decides the postion of parameters and arguemnets
#example 

# def info(name,age,number,email):
#     print(f"your name is {name}")
#     print(f"your age  is {age}")
#     print(f"your number is {number}")
#     print(f"your email is {email}")

# info()
#situation 1 -> you have to provide age before name 
#you have default arguements/keyword arguements

# info(age=21,name="shubh", number=7992429987,email="abcd@gmail.com")
# info("shubh", 21,email="dhhujee", number=62398013880)
# you cannot use any positional arguements after keyword arguements


# situation 2 -> you don't have the number of one student

#here we can use default parameters

# def info(name,age,email,number = None):
#     print(f"your name is {name}")
#     print(f"your age  is {age}")
#     print(f"your number is {number}")
#     print(f"your email is {email}")

# info("shubh", 21, "shubh@gmail.com",79786806890)
#after default parameters you cannot use normal parameters

#stack memory

# def hello1():
#     hello2()
#     print("hello1")

# def hello2():
#     hello3()
#     print("hello2")

# def hello3():
#     hello4()
#     print("hello3")

# def hello4():
#     hello1() -> reccursion will happen here which means func calling func itself
#     print("hello4")

# hello1()


# def hello():
#     print("how are you")
#     return "what is your name"

# print(hello()) 1st way 

# a= hello() 2nd way
# print(a)
#return is just like a break for function , we can't return multiple functions

#print numbers from 1-1
#you cannot use for loop
#you cannot use while loop
#you cannot write print 1000 times

# def numbers(n):
#     if n == 501:
#         return None
#     print(n)
#     numbers(n+1)

# numbers(1)

# def numbers(n):
#     if n == 501:
#         return None
#     numbers(n+1)
#     print(n)

# numbers(1)
"""
