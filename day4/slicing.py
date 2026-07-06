# SLICING:
# strart_index: inclusive-> read
# end_index: exclusive -> is not read (yo vanda agadi lai read garxa)
# syntax: variable[start_index : end_index]
# syntax: variable[start_index : end_index : step]


# print ot learn
a = "I am ( learning Python Basic"

# [starting_index : n+1 index]
# stating index can be [0:n] also [:n]
# ending index can be empty
print(a[0:])
print(a[7:12])
print(a[0:4])
print(a[16:22])
print(a[16:28])

fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes", "Pineapple", "Papaya", "Watermelon", "Strawberry", "Kiwi"]
# from grapes to strawberry
# print(fruits[4:9])
# # all except last 3
# print(fruits[0:7])
# # all except first 4
# print(fruits[4:10])
# # any 5
# print(fruits[2:7])

# print in even index
print(fruits[0: :2])
# in odd index
print(fruits[1: :2])
# print out the reverse
print(fruits[ : :-1])




