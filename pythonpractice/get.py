class Electricity:
    def get(self):
        self.units = int(input("enter units"))

    def calculate_bill(self):
        if self.units <= 100:
            bill = self.units * 5
        elif self.units <= 200:
            bill = self.units * 7
        else:
            bill = self.units * 10

        print("Electricity Bill:", bill)

e1 = Electricity()
e1.get()
e1.calculate_bill()