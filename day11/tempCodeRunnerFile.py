class Person:       # class defn
    name=None   # name, age, addr, gender are attributes
    age=None
    address=None
    gender=None
    
    def get_info(self,name,age,address,gender):        # self =  obj_name(ram)
        self.name=name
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