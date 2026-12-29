#type casting and type conversion
#type casting is done by the user and type conversion is done by the compiler

#1) int() - converts a value to an integer data type
#2)str() - converts a value to a string data type
#3)float() - converts a value to a float data type
#4) bool() - converts a value to a boolean data type

a = "12"
a = int(a) #type casting
print(a)

name = 12.95
print(type(name)) 

#1)0           je sab concept hai jin se hum boolean value ko samajh sakte hai
#2)0.0
#3)False
#4)""
#5)[]
#6]()
#7){}
#8)None

a = 12.45
b = 0
c = 0.0
d = "Hello"
e = ""  
f = None

print(bool(a)) 
print(bool(b))    
print(bool(c))
print(bool(d))
print(bool(e))
print(bool(f))

#input and output

age = 24
name = "John"

print("hello")
#1st way of using variable inside a statement
#2nd way we can use a for,atted string
print("My name is", name, "and I am", age, "years old.") #1-statement
print(f"My name is {name} and I am {age} years old.") #2-string


#INPUT
#input() - takes input from the user and returns it as a string data type

input("what is your age ? :-")

input("how are you ? :-") #this will give an error because of the spelling mistake in the function name

print(f"how are you your age is {age}")