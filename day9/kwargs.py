# kwargs: keywords arguments, sent multiple keyword argument to a parameter
# ** used to define kwargs, it is followed by kwargs_name and returns data in form of dictionary
def student(**kwargs):
    print(kwargs)
    print(kwargs.items())
    print(kwargs.keys())
    print(kwargs.values())
    for i,j in kwargs.items():
        # print(i)
        # print(j)
        print(f"{i} : {j}")
student(name="Ram", age=25, add="KTM", email="123@gmail.com")


# return: returns certaain value/data to the func call. By default None is returned
# return ends the func
# func based
# add two number
# multiple 3 with with the sum

def addition(num1,num2): 
    add = num1+num2
    return add

a = addition(1,2) 
print(a*3)
print(a*10)