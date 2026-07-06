def add(num1,num2):
    print(num1+num2)
def sub(num1,num2):
    print(num1-num2)
def mul(num1,num2):
    print(num1*num2)
def div(num1,num2):
    print(num1/num2)
    
try:
    while 1:
        a=int(input("Enter the value of num1: "))
        b=int(input("Enter the value of num2: "))
        op=input("Enter the operation you want to perform(+, -, *, /, //, %, **): ")
        if op=="+":
            add(a,b)
        elif op=="-":
            sub(a,b)
        elif op=="*":
            mul(a,b)   
        elif op=="/":
            div(a,b)
        else:
            print("Invalid Input")
        choice=input("Do you want to continue?(y/n)")
        if choice=="n":
            print("Finished")
            break
except ValueError:
    print("Value Error")
except ZeroDivisionError:
    print("Cannot be divided by 0")
except NameError:
    print("Name Error")