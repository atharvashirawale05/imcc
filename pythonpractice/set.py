class student:
    def __init__(self):
        self.__marks=0
    @property
    def marks(self):
        return self.__marks
    @marks.setter
    def marks(self,value):
        if value<0 or value>100:
            print("invalid marks")
        else:
            self.__marks=value

s1=student()
print("marks before:",s1.marks)
s1.marks=50
print("marks after:",s1.marks)