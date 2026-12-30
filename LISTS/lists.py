#list

#syntax of list

# l = [12,13,14,15,26,37,70]

# print(l)

# superpowers of list

#1] HAETEROGENOUS NATURE
# a list can store anykind of data type at same time

#eg
# a = [12,34,2,"hello",[1,2,3],True,(1,2,3),print("hello")]

#2] ordered:--------
# a = [10,20,30,40,50]

# print(a[0])
# print(a[0:3])

#3] mutable:---------
#you can change any value of lists.
# a = [10,20,3,40,50]

# s = "hello"
# s[1] = {}
# print = [a]

#4] duplicaties:---------
#list can store duplicate items

#a = [12,12,12,12,12,12]

#LIST TRAVERSING:---------

# a = [10,20,30,40,50]

#1] method 1= traversing over elements

# for i in a:
#     print(i)

# methode2 :interation over Index

# for i in range(5):
#     print(f"{i} ->")

# method 2 -> iterating over IndexError

# for i in range(len(a)):
#     print(f"{i} -> {a[i]}")

# print(dir(list))
# help(list)

# a =[10,20,30,40]
# a.append("hello")
# print(a)
# a.clear()
# print(a)
# b = a
# b[0] = 1000
# print(b)# in this both a & b both elements will change
# b = a.copy()
# print(b)#in this both b and a value will may be diiferent as b make their own space

# a=[10,20,30,40,10,20,10,40,10,30,10]
# print(a.count(10))

# a =[10,20,30,40]

# a.extend("hello")
# print(a)
# a.extend(range[100,1001,100])
# print(a)


# a =[10,89,45,67,30]
# for i in range(len(a)-1,-1,-1):
#     print(a[i])


# a =[10,89,45,67,30]
# b = []
# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])

# print(b)


# a =[20,10,30,40,30,10,20]
# b = []
# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])

# if a == b:
#     print("palindromic list")
# else:
#     print("not palindromic list")

# a = [20,10,30,40,30,10,20]
# a.reverse()
# print(a)
# if a == a:
#     print("palindrome")
# else:
#     ("not")

# a =[10,20,30,30,20,10]
# v = len(a)-1
# for i in range(o,len(a)//2):
#     if a[i]==a[v]:
#         v = v-1
#     else:
#         print("not a palindrome")
#         break
# else:
#     print("palindrome")

'''
# list = [1,2,3,4,5]
# n = len(list)
# sum = 0

#for elem in list:
#     sum += elem 
# print(f"mean is {sum/n}")
'''

# write a python program to remove duplication elements from a list while keeping

'''
# list = [1,2,2,3,1,4]
# res = []
# for n in list:
#     if n not in res:
#         res.append(n)
# print(res)
'''
# Find the largest element in the list:---
'''
# l = [12,23,52,11,2,]
# m = l[0]
# index = 0
# for i in range(1,len(l)):
#     if l[i] > m :
#         index  = i
#         m = l[i]

# print(f"your number is {m} at {index} index")
'''

#buble sorting:---
'''
# l = [31,21,10,51,16]

# for j in range(len(l)-1):
#     for i in range(len(l)-1-j):
#         if l[i] > l[i+1]:
#             l[i],l[i+1] = l[i+1],l[i]

# print(l)
'''

#Searching :----
#1] linear search:
#2] binary search:

#1] linear search:-
'''
a = [12,23,45,56,78,89]

target = int(input("please emter your number: "))
for i in a:
    if a[i] == target:
        print("element found")
        break
    else:
        print("enrt no:- ")
'''
#2] binary search:-


























