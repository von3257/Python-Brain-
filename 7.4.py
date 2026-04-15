#7.4
slow = 1
medium = 2
fast = 3

class Fan:
    def __init__(self, speed = slow, radius = 5, color = "blue", on = False):
        self.__speed = speed
        self.__radius = radius
        self.__color = color
        self.__on = on

    def getspeed(self):
        return self.__speed
    def getradius(self):
        return self.__radius
    def getcolor(self):
        return self.__color
    def geton(self):
        return self.__on

    def setspeed(self, speed):
        self.__speed = speed

    def setradius(self, radius):
        self.__radius = radius

    def setcolor(self, color):
        self.__color = color

    def seton(self, on):
        self.__on = on

def display(fan):
    print("Speed:", fan.getspeed())
    print("Color:", fan.getcolor())
    print("Radius:", fan.getradius())
    print("Fan is on!" if fan.geton() else "Fan is off!")
    print()

def main():
    fan1 = Fan()
    fan1.setspeed(fast)
    fan1.setradius(10)
    fan1.setcolor("yellow")
    fan1.seton(True)
    display(fan1)

    fan2 = Fan()
    fan2.setspeed(medium)
    fan2.setradius(5)
    fan2.setcolor("blue")
    fan2.seton(False)
    display(fan2)

main()
