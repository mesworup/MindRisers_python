# Inheritance: super class and sub class, parent class and child class, base class and derived class
# parent class properties can be used by child class
# child class can have own attribute and methods
# override: properties in parent class is modified in child class: method name in child class should be same
# reusability

class Vehicle:
    brand= None
    model= None
    color= None
    
    def get_info(self, brand,model,color):
        self.brand=brand
        self.model=model
        self.color=color
        
    def intro(self):
        print(f"""Brand: {self.brand}
              Model: {self.model}
              Color: {self.color}""")

class EV(Vehicle):   #child class
    capacity=None
    def get_capacity(self,cap):
        self.capacity=cap

    def intro(self):
        print(f"""Brand: {self.brand}
              Model: {self.model}
              Color: {self.color}
              Capacity: {self.capacity}""")

class Bus(Vehicle):
    pass

class Car(Vehicle):
    pass

ev1=EV()
ev1.get_info("Brand","Model","Color")
ev1.get_capacity("7")
ev1.intro()


# todo:
# create animal class, attributes: eye, ears, leg,...
# methods: get_info(), show_info()
# create dog class, attributes: name, method:move(), sound(), get_info(), show_info()
# create bird class, attributes: name, methods: move(), sound()
# create an object of each child class

class Animal:
    eye=None
    ears=None
    legs=None
    
    def get_info(self,eye,ears,legs):
        self.eye=eye
        self.ears.ears
        self.legs=legs
    
    def show_info(self):
        print(f"""Eye: {self.eye}
              Ears: {self.ears}
              Legs: {self.legs}
            """)