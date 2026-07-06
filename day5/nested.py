# # Nested statement: nested if
# The statements of the code below is not correct just and example.
# a = 5
# b = 5
# c = 10
# if a>b:
#     print("a is greater than b.")
#     if a>c:
#         print("a is the greatest.")
#     elif a <c:
#         print("c is the greatestt")
# elif a==b:
#     print("a and b are equal.")
# elif a<b:
#     print("b is greater than a.")
# else:
#     print("Else block")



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