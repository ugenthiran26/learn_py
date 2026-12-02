class Account:

    def __init__(self, name, balance):
        self.name = name              # public
        self.__balance = balance      # private
        self.__history = []           # private list to store transactions

    # getter
    def get_balance(self):
        return self.__balance

    # deposit
    def deposit(self, amount):
        self.__balance += amount
        self.__history.append("deposit " + str(amount))
        print("deposited:", amount)

    # withdraw
    def withdraw(self, amount):
        self.__balance -= amount
        self.__history.append("withdraw " + str(amount))
        print("withdrawn:", amount)

    # show history
    def show_history(self):
        print("history of", self.name)
        for item in self.__history:
            print("-", item)


a = Account("Arun", 1000)
print("balance:", a.get_balance())

a.deposit(500)
a.withdraw(300)

print("balance:", a.get_balance())
a.show_history()
