class Student:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if value.strip() != "":
            self.__name = value
        else:
            print("Name cannot be empty!")

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self, value):
        if 0 <= value <= 100:
            self.__marks = value
        else:
            print("Marks must be between 0 and 100!")


s1 = Student("Rahul", 85)

# Reading values
print("Name:", s1.name)
print("Marks:", s1.marks)

# Updating values
s1.name = "Amit"
s1.marks = 95

print("\nAfter updating:")
print("Name:", s1.name)
print("Marks:", s1.marks)

# Invalid marks
s1.marks = 150

print("\nFinal marks:", s1.marks)