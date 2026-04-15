#7.2
class Stock:
    def __init__(self, name, symbol, prevprice, currprice):
        self.__name = name
        self.__symbol = symbol
        self.__prevprice = prevprice
        self.__currprice = currprice

    def getname(self):
        return self.__name
    def getsymbol(self):
        return self.__symbol
    def getpreviousprice(self):
        return self.__prevprice
    def getcurrentprice(self):
        return self.__currprice
    def setpreviousprice(self, prevprice):
        self.__prevprice = prevprice
    def setcurrentprice(self, currprice):
        self.__currprice = currprice
    def getchangepercent(self):
        return format((self.__currprice - self.__prevprice) * 100 / self.__prevprice, "5.2f")

def main():
    stock = Stock("Intel Corporation", "INTC", 20.5, 20.35)
    print(f"The price change is {stock.getchangepercent()}%")

main()

