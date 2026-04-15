# This is code written for Chapter 11, Activity 13

def locatelargest(a):
    maxvalue = a[0][0]
    location = [0, 0]

    for row in range(len(a)):
        for col in range(len(a[row])):
            if a[row][col] > maxvalue:
                maxvalue = a[row][col]
                location = [row, col]
    return location

def main():
    rows = (input("Enter the number of rows in the list: "))
    matrix = []

    for i in range(rows):
        rowinput = input(f"Enter row {i + 1} one space in between: ")
        row = [eval(x) for x in rowinput.split()]
        matrix.append(row)

    largestlocation = locatelargest(matrix)
    print(f"The location of the largest element is at ({largestlocation[0] + 1}, {largestlocation[1] + 1})")

main()
