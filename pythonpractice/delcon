class student:
    count=0
    def __init__(self,name):
        self.name=name
        student.count += 1
        print("object created")
    def __del__(self):
        student.count -= 1
        print("object deleted")
    @classmethod
    def total(cls):
        print("total objects:",cls.count)
s1=student("A")
s2=student("b")
s3=student("c")
student.total()
del s2
student.total()