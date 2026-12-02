class Student:

    def __init__(self, name, age, mark):
        self.name = name        # public variable
        self._age = age         # protected variable
        self.__mark = mark      # private variable

    # public method
    def show(self):
        print("name:", self.name)

    # protected method
    def _show_age(self):
        print("age:", self._age)

    # private method
    def __show_mark(self):
        print("mark:", self.__mark)

    # public method to reach the private method
    def call_mark(self):
        self.__show_mark()


s = Student("Arun", 21, 85)

# variables
print("public:", s.name)
print("protected:", s._age)

# methods
s.show()           # public method
s._show_age()      # protected method (works, but avoid outside the class)
s.call_mark()      # private method through a public method
