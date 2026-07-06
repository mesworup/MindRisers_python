#string
a='hello\'s'
a="hello\"s"
print(a)

#integer:whole numbers
i=52
print(i)
print(type(i))

#float:decimal number
f=1.3
print(type(f))
print(f)

#boolean:True,False
b=True
print(b)
print(type(b))

#None data type
n=None
print(n)
print(type(n))

#Group datatype
#list:[] used to define list,multiple data of multiple datatypes,mutable or changeable
my_list=['hello',50,55.5,True]
print(my_list)
print(type(my_list))

#tuple:() used to define tuple,multiple data of multiple datatypes,immutable or non-changeable
my_tuple=('hello',50,55.5,True)
print(my_tuple)
print(type(my_tuple))

#set:{} used to define set,multiple data of multiple datatypes,unordered,no duplicate data
my_set={'hello',50,55.5,True,'hello'}
print(my_set)
print(type(my_set))

#dictionaries:{} used to define dictionary,key_value pair,key must be unique
my_dict={
    1:'ram',
    2:'sita'
}
print(my_dict)
print(type(my_dict))