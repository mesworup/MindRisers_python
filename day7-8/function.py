# Functions: like variable, block of code iss assigned to a function
# Specific task,

# def func_name():
#    <func_satement>

# func for addition

def add(num1,num2): # func_def
    print(num1+num2)
add(1,2) # func_call


# parameter: variables defined inside the paranthesis in function defination
# arguments: variables defined inside paranthesis in function call
# parameter accepts the data sent through argument
def intro(name, age, address):
    print(f"My name is {name} and i am {age} years old. I live in {address}")

n="Ram"
a=35
add="TKM"
intro(n,a,add)


# Types of arguments:
# Positional rguments: parameter ra argument ko postion ma jun hunxa tehi vale read garxa
# 1st parameter takes 1st argument, 2nd parameter takes 2nd argument
def intro(name, age, address):
    print(f"My name is {name} and i am {age} years old. I live in {address}")

n="Ram"
a=35
add="TKM"
intro("Ram",35, "KTM")
intro(35,"Ram","KTM")


# Key arguments: data directly assigned to the parameter when function call
def intro(name, age, address):
    print(f"My name is {name} and I am {age} years old. I live in {address}")

intro(name="Ram", age=35, address= "KTM")


# Default arguments:  if arguments are not defined then the default value is used
# Default values are defined directly in the parameter
def intro(name="Dafault", age=None, address="Default"):
    print(f"My name is {name} and i am {age} years old. I live in {address}")

intro()
intro("Ram", 35, "KTM")


# local and global variable
# global variable can be used or access anywhere in the program
# local variable can be used inside that function only
a = 15  # a is a global variable
def addition(first):
    b = 5
    print("Local")
    print(a)
    print(b)
    

addition(a)
print("Global")
print(a)


# we can access global variables but cannot manipulate it
# but we can manipulate using < global > keyword
a = 15  # a is a global variable
def addition(first):
    global a
    a+=5
    b = 5
    print("Local")
    print(a)
    print(b)
    

addition(a)
print("Global")
print(a)


    
