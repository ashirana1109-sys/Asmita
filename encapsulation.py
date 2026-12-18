# public

class student:
    def __init__(self,name):
        self.name=name
obj=student("Asmita")
print(obj.name)


# protected

class student:
    def __init__(self,money,name):
        self.name=name
        self._money=money
obj=student(10000,"Asmita")
print(obj.name) 
print(obj._money)  


# private

class bankaccount:
    def __init__(self,balance):
        self.__balance=balance
    # getter
    def show_balance(self):
        print(self.__balance)
obj=bankaccount(5000)
obj.show_balance()            


# withdraw/deposit example

class bankaccount:
    def __init__(self,balance):
        self.__balance=balance
    # setter
    def deposit(self,ammount):
        if ammount>0:
            self.__balance+=ammount
        else:
            print("invalid ammount") 
    # getter
    def show_balance(self):
        print(self.__balance)
    # withdraw
    def withdraw(self,ammount):
        if ammount<=self.__balance:
            self.__balance-=ammount
        print("ammount withdraw")    
obj=bankaccount(11) 
obj.deposit(11) 
obj.withdraw(10)
obj.show_balance()                