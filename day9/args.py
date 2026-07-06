# args: * is used to define args, an * is followwed by the args_name
# a parameter accepts multiple datas, accepts data in tuple format

# add the data sent to the function
def addition(*args):
    total=0
    for i in args:
        total+=i
    print(total)
    
addition(4,5,3,4)
addition(1,2,3,4,5,5,6,7)
addition(1,29,3,45,5,50,6,6,75)

# create a func that print out the introduction of the user name sent to it 
# eg: I am...

def intro(*in_args):
    for i in in_args:
        print(f"HI, My name is {i}.")

intro("Ram", "Sita", "Hari")