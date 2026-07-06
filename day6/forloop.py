# for loop:
# iterable: sequencial data(group data and string data)
# iterator: process off moving ffrom frist index of data to last index in the interable 
# iteration: variable used to perform iteration in iterable

# syntax:
#   for iterator in iterable:
#       <statements>


# a=[1,2,3,4,5,]
# for i in a:
#     print("For loop",i)
    
# todo:
# create a list of your hobbies
# print out a statement using each hobbies

hobbies=["dancing", "gaming", "singing"]
for i in hobbies:
    print(f"I like {i}")
    
# create a list dictionary with name, age, contact
# using for loop print out the introduction of the user in the list

a=[{
    "name":"hari",
    "age":"13",
    "contact":"98000000",
    "address":"patan"
},
{
    "name":"ram",
    "age":"14",
    "contact":"98100000",
    "address":"ktm"
}]

for i in a:
    print(f"Hi! My name is {i["name"]}. I am {i["age"]} years old. You can call me at {i["contact"]}. I am from {i["address"]}.")


# a = "Python Basics"
# print out each characters

a = "Python Basics"
for i in a:
    print(i)
    

# a=[1,2,3,4,5,]
#print sum of a variable

a=[1,2,3,4,5,6]
sum=0
for i in a:
    sum+=i
print("The sum is",sum)


z=["apple","mango","watermelon","cat","dog","mouse","butterfly"]
# print the number of times the loop is executed using iterable z
num=0
for i in z:
    print(i)
    num+=1
print("The number of times the loop is executed is",num)

x=("1","15","6","13","18","9")
# find the greatest and print
# find the smallest and print
y=[int(i) for i in x]
g=y[0]
s=y[0]
for i in y:
    if i>g:
        g=i
    if i<s:
        s=i
print(g)
print(s)