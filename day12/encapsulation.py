# Encapsulation: properties are bind into a single unit, data hiding(restrict direct calls)
# "__" used to define private method and attribute: they can only be called within the class itself
# punlic methods are used to call the private methods and attributes
# object cant call the private methods and attributes directly, a public method has to be deefined to call them
class Login:
    username= None
    password=None
    
    def get_info(self, username, password):
        self.username=username
        self.password=password
        
    def show(self):
        print(f"""Username: {self.username}
              Pasword: {self.password}""")
    
p1=Login()
p1.get_info("Ram","1234")
print(p1.username)
print(p1.password)

# using "__"
class Login:
    __username= None        # private attribute
    __password=None         # private attribute
    
    def get_info(self, username, password):
        self.__username=username
        self.__password=password
        
    def __show(self):       # private attribute
        print(f"""Username: {self.__username}
              Pasword: {self.__password}""")
    
    def calls(self):        # public attribute
        self.__show(self)
p1=Login()
p1.get_info("Ram","1234")
p1.calls()

