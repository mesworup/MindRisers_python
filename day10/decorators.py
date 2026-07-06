# Decorators:
def func2():
    print("this is a 2nd function")

def func(a):
    print("this is a first function")
    a()

func(func2)


# use of decorator
def intro(a):
    print("Performing Arithmetic operations")
    a()

@intro      # intro(add)
def add():
    print("Sum:",5+10)
    
# intro(add)