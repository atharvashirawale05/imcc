class Student:
    college="IMCC"
    def __init__(self,name,rollno):
        self.name=name
        self.__rollno=rollno
    def display(self):
        print(Student.college)
        print(self.name)
        print(self.__rollno)
s1=Student("om",45)
s2=Student("raj",46)
s1.display()
s2.display()