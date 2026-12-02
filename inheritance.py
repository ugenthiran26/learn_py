class father:
    
    def house(self):
        print("Father has a house")

class mother(father):

    def car(self):
        print("Mother has a car")

class child(mother):

    def bike(self):
        print("Child has a bike")

c1 = child()
c1.house()
c1.car()
c1.bike()
