class student:
    def get_name(self):
        self.name=input("enter name:")

class course(student):
    def get_course(self):
        self.course=input("enter course")
class company(course):
    def get_company(self):
        self.company=input("enter company:")
    def show(self):
        print("name",self.name)
        print("course",self.course)
        print("company",self.company)
p1=company()
p1.get_name()
p1.get_course()
p1.get_company()
p1.show()