class BankAccount:
    def __init__(self,balance):
        self.__balance=balance
    @property
    def bal(self):
        return self.__balance
    @bal.setter
    def bal(self,value):
        if value > 0:
            self.__balance = value
        else:
            print("invalid balance")

s1=BankAccount(1000)
print("Balance:",s1.bal)
s1.bal=8000
print("updated balance:",s1.bal)
s1.bal=-500
print("final balance:",s1.bal)
