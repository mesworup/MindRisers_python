# todo: implementing while loop
# get two numbers from user(a,b)
# check the greater number and print it out
# if a is greate than b print a statement {a} is greater than {b}
# if a is less than b
# if a and b are equal
# ask if they want to continue: yes: interate the code, no: terminate the loop
# add exceepton handling and function

def great():
    if a>b:
        print(f"{a} is greater than {b}.")
    elif a==b:
        print(f"{a} and {b} are equal.")
    elif a<b:
        print(f"{b} is greater than {a}.")
    else:
        print("Invalid")
    
try:
    while 1:
        a=int(input("Enter the value of a: "))
        b=int(input("Enter the value of b: "))
        great()
        choice=input("Do you want to continue?(y/n)")
        if choice=="n":
            break
except ValueError:
    print("Value Error")
except NameError:
    print("Name Error")

    
    
            

# simple calculator
# get two numbers from user and a operator(+,-,*,/)
# if the operator is +, print the sum of two number
# if the operator is -, print the subtraction of two number
# if the operator is *, print the multiple of two number
# if the operator is /, print the division of two number
# ask if they want to continue: yes: interate the code, no: terminate the loop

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



# get user's exam marks
# if the mark is greater than 100 and less than 0, print a statment
# if the mark is greater than 90 and less then 100, print a statment("Excekllent")
# if the mark is greater than 80 and less than 90 , print a statement
# if the mark is greater than 70 and less than 80 , print a statement
# if the mark is greater than 60 and less than 70 , print a statement
# if the mark is greater than 50 and less than 60 , print a statement
# if the mark is greater than 40 and less than 50 , print a statement
# if the mark is less than 40, print a statment
# ask if they want to continue: yes: interate the code, no: terminate the loop

def result():
    if marks>=90 and marks<=100:
        print("Excellent Marks")
    elif marks>=80 and marks <90:
        print("Very Good result.")
    elif marks>=70 and marks <80:
        print("Good result.")
    elif marks>=60 and marks <70:
        print("Can be better.")
    elif marks>=50 and marks <60:
        print("Satisfactory.")
    elif marks>=40 and marks <50:
        print("Not so good.")
    elif marks <40:
        print("You failed.")
    else:
        print("Invalid Input.")

try:
    while 1:
        marks=int(input("Enter the marks of your examination: "))
        result()
        choice=input("Do you want to continue?(y/n)")
        if choice=="n":
            break
except ValueError:
    print("Value Error")
except NameError:
    print("Name Error")


# define a dictionary username as key and password as value
# get the username and password from the user
# check if the username exists in the dictioney
# if yes: check if the password is correct(if yes: print Valid or Verified user, if no: print password incorrect)
# if no: print the statement(eg: Invalid username)
# ask if they want to continue: yes: interate the code, no: terminate the loop



cred={
    "Ram":"1234",
    "Shyam":"1111",
    "Sita":"2222",
    "Hari":"3333",
}
def verify():
    if user in cred:
        pwd=input("Enter your password: ")
        if pwd==cred[user]:
            print(f"Welcome {user}")
        else:
            print("Incorrect Password")
    else:
        print("User doesnt exist.")
        
try:
    while 1:
        user=input("Enter your username: ")
        verify()
        choice=input("Do you want to continue?(y/n)")
        if choice=="n":
            break
except ValueError:
    print("Value Error")
except NameError:
    print("Name Error")
    
    
