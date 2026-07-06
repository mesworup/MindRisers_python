# OOP: Object Oriented Programming
# class: structure, blueprint
# object: data created using class


# Syntax:
#   class class_name:
#       attributes=variables
#       methods=functions

class Person:       # class defn
    name=None   # name, age, addr, gender are attributes
    age=None
    address=None
    gender=None
    
    def get_info(self,name,age,address,gender): # self = object_name       # self =  obj_name(ram)
        self.name=name             # self.attribute_name calls the attribute of the class
        self.age=age
        self.address=address
        self.gender=gender
        
    def intro(self):
        print(f"""Name: {self.name}
              age: {self.age}
              Address: {self.address}
              Gender: {self.gender}""")
    
ram = Person()     # self = object, Person() = class call
ram.get_info("Ram","35", "KTM", "Male")        # self ma ram janxa
ram.intro()

sita = Person()     # sita = object, Person() = class call
sita.name = "sita"
sita.age = "30"
sita.address = "BKT"
sita.gender = "Female"
sita.intro()


# todo:
# atributes: model, brand, color
# create 2 objects

class Car:
    brand=None
    model=None
    color=None
    
car1=Car()
car1.brand="Skoda"
car1.model="Kusaq"
car1.color="Black"
print(car1.brand)
print(car1.model)
print(car1.color)

car2=Car()
car1.brand="Volkswagon"
car1.model="Polo"
car1.color="Green"
print(car1.brand)
print(car1.model)
print(car1.color)