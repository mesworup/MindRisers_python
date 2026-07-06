# Simple Calculator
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
    
# get user's exam marks
# if the mark is greater than 100 and less than 0, print a statment
# if the mark is greater than 90 and less then 100, print a statment("Excekllent")
# if the mark is greater than 80 and less than 90 , print a statement
# if the mark is greater than 70 and less than 80 , print a statement
# if the mark is greater than 60 and less than 70 , print a statement
# if the mark is greater than 50 and less than 60 , print a statement
# if the mark is greater than 40 and less than 50 , print a statement
# if the mark is less than 40, print a statment

marks=int(input("Enter the marks of your examination: "))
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
    
    
# define a dictionary username as key and password as value
# get the username and password from the user
# check if the username exists in the dictioney
# if yes: check if the password is correct(if yes: print Valid or Verified user, if no: print password incorrect)
# if no: print the statement(eg: Invalid username)

cred={
    "Ram":"1234",
    "Shyam":"1111",
    "Sita":"2222",
    "Hari":"3333",
}
user=input("Enter your username: ")
if user in cred:
    pwd=input("Enter your password: ")
    if pwd==cred[user]:
        print(f"Welcome {user}")
    else:
        print("Incorrect Password")
else:
    print("User doesnt exist.")
    
# VOTING ELIGIBILITY
# get user age
# if user age > 18:
#    ask if they have voting card:
#   if yes: print a statement
#   if no: 
#       ask if they want to create on
#       if yes: print a statement
#       if no: print a statement
# if user age < 18:

age=int(input("Enter the age: "))
if age>=18:
    print("You are eligible to vote.")
    card=input("Do you have voting card?(y/n)")
    if card == "y":
        print("Good")
    elif card == "n":
        create=input("Do you want to create a card?(y/n)")
        if create == "y":
            print("You can visit the official site.")
        elif create == "n":
            print("You do not want to create one.")
        else:
            print("Invalid input")
    else:
            print("Invalid input")
else:
    print("You are not eligible to vote.")
    
    
# Licence
# get user age
# if user age < 18: 
#     print statment
#     ask if they can to get one(yes/no)
#     if yes: print a statement
#     if no: print a statement
#       one statement for invalid choice(optional)
# if user age >= 18:
#      print a stetement
#     ask if they have Licence:
#     if yes: print a statement:
#     if no: 
#        ask if you want to create one
#        if yes: print a statement
#        if no: print a statement
#        one statement for invalid choice(optional)
#     if not yes or no: a statement for the choice(optional)

age=int(input("Enter the age: "))
if age>=18:
    print("You are at the age to get a licence.")
    card=input("Do you have Licence?(y/n)")
    if card == "y":
        print("Good! You can drive on the road.")
    elif card == "n":
        create=input("Do you want to create one?(y/n).")  
        if create == "y":
            print("Fill up this application.")
        elif create == "n":
            print("You can take your time and practice driving first.")      
        else:
            print("Invalid input. Please choose y or n.")
    else:
        print("Invalid input")
elif age<18:
    want=input("Do you want to get a licence infuture?(y/n)")
    if want=="y":
        print("Then you must first be 18 years old.")
    elif want =="n":
        print("So you dont want to drive in future.")
else:
    print("You havent entered your age correctly.")
