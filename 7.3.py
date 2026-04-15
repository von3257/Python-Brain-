#7.3
class account:
    def __init__(self, id = 0, balance = 100, annualrate = 0):
        self.__id = id
        self.__balance = balance
        self.__annualrate = annualrate
    def getid(self):
        return self.__id
    def setid(self, id):
        self.__id = id

    def getbalance(self):
        return self.__balance
    def setbalance(self, balance):
        self.__balance = balance

    def annualrate(self):
        return self.__annualrate
    def setannualrate(self, annualrate):
        self.__annualrate = annualrate

    def getmonthlyrate(self):
        return self.__annualrate / 12 / 100
    def getmonthlyinterest(self):
        return(self.__balance * self.getmonthlyrate())

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            return True
        else:
            return False

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return True
        else:
            return False

def main():
    account1 = account(1122, 20000, 4.5)
    account1.withdraw(2500)
    account1.deposit(3000)

    print("Account ID: ",account1.getid())
    print("Balance: ", account1.getbalance())
    print("Monthly Interest Rate: ",account1.getmonthlyrate() * 100)
    print("Monthly Interest: ", account1.getmonthlyinterest())

main()