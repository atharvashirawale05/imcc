class student:
    def __init__(self):
        self.__name=""
        self.__rollno=0
        self.__marks=0
    def set_data(self,name,rollno,marks):
        self.__name=name
        self.__rollno=rollno
        if 0<=marks<=100:
            self.__marks=marks
        else:
            print("invalid marks")
    def get_data(self):
        print("Name:",self.__name)
        print("rollno:",self.__rollno)
        print("marks:",self.__marks)
s1=student()
name=input("enter name:")
rollno=int(input("enter roll:"))
marks=int(input("marks:"))
s1.set_data(name,rollno,marks)
s1.get_data()