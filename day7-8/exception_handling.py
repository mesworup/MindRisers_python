# Exception Handling: exception that raise during the execution of program

# try-except blocks
# try: block of code that eaise exception are placed in try block
# except: block of code that is to be executed when exception raises in try block
#finally: block of code that is executed in case of exception raises or not
# only one caatch all except block is to be defined
# # multiple error specific except blocks can be defined
# try:
#     a = int(input("Enter a number: "))
#     print(a + 5)
# except ValueError:
#     print("Value Error")
# except NameError:
#     print("A is not definded.")
# except:
#     print("Catch all except block")
# finally:
#     print("Exception Handling done")

# Simple Calculator with exception handling
try:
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
except ValueError:
    print("Value Error")
except ZeroDivisionError:
    print("Cannot be divided by 0")
except NameError:
    print("Name Error")
