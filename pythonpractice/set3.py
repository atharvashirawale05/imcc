import math as m
class Student:
    def __init__(self):
        self.__name=""
        self.__python=0
        self.__dsa=0
        self.__java=0
    def set_data(self,name,python,dsa,java):
        self.__name=name
        self.__python=python
        self.__dsa=dsa
        self.__java=java
    def get_data(self):
        total=self.__python + self.__dsa + self.__java
        per=m.ceil(total/3)
        print("name:",self.__name)
        print("python:",self.__python)
        print("dsa:",self.__dsa)
        print("java:",self.__java)
        print("total:",total)
        print("percentage:",per)
s1=Student()
s1.set_data("raj",75,85,95)
s1.get_data()
s2=Student()
name=input("enter name:")
python=int(input("enter python:"))
dsa=int(input("enter dsa:"))
java=int(input("enter java:"))
s2.set_data(name,python,dsa,java)
s2.get_data()