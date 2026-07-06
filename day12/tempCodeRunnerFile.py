class Login:
    __username= None
    __password=None
    
    def get_info(self, username, password):
        self.__username=username
        self.__password=password
        
    def show(self):
        print(f"""Username: {self.__username}
              Pasword: {self.__password}""")
    
p1=Login()
p1.get_info("Ram","1234")
p1.show()
print(p1.__username)
print(p1.__password)