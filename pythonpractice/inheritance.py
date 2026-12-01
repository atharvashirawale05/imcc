class father:
    def skill(self):
        print("father skill:,driving")
class mother:
    def skill(self):
        print("mother skill:cooking")
class child(father,mother):
    pass
c=child()
c.skill()