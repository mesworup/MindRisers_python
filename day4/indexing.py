# INDEXING:
# postive index bata forward janxa
# negative  index bata backward janxa
# a = "Hello"
# print(a[0])
# print(a[1])
# # print(a[4])

# b = "I am ( learning"
# print(b[5])

# count position or index of data
fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes", "Pineapple", "Papaya", "Watermelon", "Strawberry", "Kiwi"]
print(fruits[3])
fruits[3] = "Cat" # list mutable
print(fruits[3])

# in dict use key to access the value assigned in it
my_dict = {"name":"ram", "age":35, "contact":"90900909", "address":"ktm"}
print(my_dict["name"])
my_dict["name"] = "Sita" # assigning new value to key
print(my_dict) 

# in tuple data are immutable
fruit = ("Apple", "Banana", "Mango", "Orange", "Grapes", "Pineapple", "Papaya", "Watermelon", "Strawberry", "Kiwi")
print(fruit[3])
fruit[3] = "Cat" # tuple immutable so error occurs
print(fruit[3])
