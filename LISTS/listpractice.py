#1] Find the smallest element:---
'''
n = [12,5,23,8,17]

small =n[0]

for i in n:
    if i < small:
        small = len(n)

print(f"smallest no is: {small}")
'''
#2] Count Positive and Negative Number:---
'''
n = [10,-5,20,-8,0,7]

positive = 0
negative = 0

for i in n:
    if i > 0:
        positive += 1
    elif i < 0:
        negative += 1
print(f"positive no:{positive}")
print(f"negative no:{negative}")
'''
#3] Calculate the Average:---
'''
n = [10,20,30,40]

total = 0

for i in n:
    total += i

average = total / len(n)

print(f"average: {average}")
'''
#4] Count occurrences of an element:---
'''
n = [2,4,2,6,2,8]
num = 2
count = 0  
for i in n:
    if i == num:
        count += 1
print(f"occurrence: {count}")
'''
#5] Print Elements at Even Indices:---

n = [10,20,30,40,50,60]

result = []

for i in range(len(n)):
    if i % 2 == 0:
        result.append(n[i])

print(result)
 







