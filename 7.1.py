#7.1
class rectangle:
    def __init__(self, width=1, height=2):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height
    def perimeter(self):
        return 2 * (self.width + self.height)

def main():
    rect1 = rectangle(4,40)
    rect2 = rectangle(3.5, 35.7)

    print("\tRectangle One")
    print("Width:", rect1.width)
    print("Area:", round(rect1.area(),2))
    print("Perimeter:", rect1.perimeter())

    print("\tRectangle Two")
    print("Width:", rect2.width)
    print("Area:", round(rect2.area(),2))
    print("Perimeter:", rect2.perimeter())

main()