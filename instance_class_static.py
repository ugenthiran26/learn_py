class Student:

    college = "ABC College"       # class variable

    def __init__(self, name):
        self.name = name          # instance variable

    # instance method
    def show(self):
        print("name:", self.name)

    # class method
    @classmethod
    def show_college(cls):
        print("college:", cls.college)

    # static method
    @staticmethod
    def add(a, b):
        return a + b


s = Student("Arun")

s.show()                       # needs an object
Student.show_college()         # works with class name
print("sum:", Student.add(2, 3))   # no self, no cls