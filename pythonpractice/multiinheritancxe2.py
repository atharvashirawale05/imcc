class student:
    def get_name(self):
        self.name=input("enter name:")
class marks(student):
    def get_marks(self):
        self.marks=float(input("enter marks:"))
class result(marks):
    def calculate(self):
        if self.marks>=40:
            self.status="pass"
        else:
            self.status="fail"
    def display(self):
        print("name:",self.name)
        print("marks:",self.marks)
        print("result:",self.status)
p1=result()
p1.get_name()
p1.get_marks()
p1.calculate()
p1.display()