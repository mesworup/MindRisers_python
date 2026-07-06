# create class Bank
# attributes: username, accountnumber, accountbalance
# methods to get the userinfo and show them to the user
# create private attributes and methods to restrict direct calls 

class Bank:
    __username=None
    __accountnumber=None
    __accountbalance=None
    
    def get_info(self,username,accountnumber,accountbalance):
        self.__username=username
        self.__accountnumber=accountnumber
        self.__accountbalance=accountbalance
    
    def __showinfo(self):
        print(f"""Usernamee: {self.__username}
Account Number: {self.__accountnumber}
Account Balance: {self.__accountbalance}""")
    
    def call(self):
        self.__showinfo()
    
b1=Bank()
b1.get_info("Ram","11111","100")
b1.call()
