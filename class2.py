#type convertion and type casting

age =int(input("what is your age ? :-")) #type casting

#operators

#arithmetic operators
#the arithmetic operators are used to perform mathematical operations on numbers
print(5 + 3)  # addition
print(5 - 3)  # subtraction
print(5 * 3)  # multiplication
print(5 / 3)  # division
print(5 % 3)  # modulo
print(5 ** 3) # exponentiation

#basic division will always return a float value
#basic multiplication will always return a float value

print(5 // 3) #floor division
#the floor division operator returns the largest integer less than or equal to the result of the division
#this operator is used when we want to get the integer part of the division result
#this will automatically change your data type to integer

# % (modulo) operator returns the (remainder) of the division
print(5 % 3)  # output: 2

# ** (exponentiation) operator returns the result of raising the first operand to the (power) of the second operand
# this operation is used for power calculations
print(5 ** 3) # output: 125

# take inpute of 3 number - principal, rate of interest, time
# calculate simple interest using the formula - (principal * rate of interest * time) / 100

principal = float(input("Enter the principal amount: "))
rate_of_interest = float(input("Enter the rate of interest: "))
time = float(input("Enter the time in years: "))

simple_interest = (principal * rate_of_interest * time) / 100
print("The simple interest is:", simple_interest)

#calculate the compound interest using the formula - principal * (1 + rate of interest / 100) ** time - principal
compound_interest = principal * (1 + rate_of_interest / 100) ** time - principal
print("The compound interest is:", compound_interest)       
    