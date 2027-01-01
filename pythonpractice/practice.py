class student:
    def __init__(self):
        self.__marks=85

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self,value):
        if 0<=value<=100:
            self.__marks=value

obj=student()
print("marks",obj.marks)
obj.marks=89
print("marks",obj.marks)