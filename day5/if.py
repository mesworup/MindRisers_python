# if else: conditional statement
# if and elif block takes condition but else block does not take condition
# multiple elif block can be defined but id and else only one
# condition must be true to execute the if blocks
# else block is executed if the conditions in uper blocks are False
# syntax:
# if <condition> :
#    <statement>
# else:
# #    <statement>

a = 5
b = 5
if a>b:
    print("a is greater than b.")
elif a==b:
    print("a and b are equal.")
elif a<b:
    print("b is greater than a.")
else:
    print("Else block")


# get 2 numbers from user and check the greateser andd print it out
a=int(input("Enter the value of a: "))
b=int(input("Enter the value of b: "))

if a>b:
    print(f"{a} is greater than {b}.")
elif a==b:
    print(f"{a} and {b} are equal.")
elif a<b:
    print(f"{b} is greater than {a}.")
else:
    print("Invalid")


# simple calculator
# get two numbers from user and a operator(+,-,*,/)
# if the operator is +, print the sum of two number
# if the operator is -, print the subtraction of two number
# if the operator is *, print the multiple of two number
# if the operator is /, print the division of two number

num1=int(input("Enter the value of num1: "))
num2=int(input("Enter the value of num2: "))
op=input("Enter the operation you want to perform(+, -, *, /, //, %, **): ")
if op=="+":
    print(num1+num2)
elif op=="-":
    print(num1-num2)
elif op=="*":
    print(num1*num2)
elif op=="/":
    print(num1/num2)
elif op=="//":
    print(num1//num2)
elif op=="%":
    print(num1%num2)
elif op=="**":
    print(num1**num2)
else:
    print("Invalid Input")
    

