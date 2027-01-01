class Student:
    def __init__(self,name,age):
        self.__name=name
        self.__age=age
    def get_age(self):
        return self.__age
    def set_age(self,age):
        self.__age=age

s1=Student("atharva",21)
print("old age:",s1.get_age() )
s1.set_age(22)
print("new age:",s1.get_age())