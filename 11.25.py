# This is code written for Chapter 11, Activity 25

def ismarkovmatrix(m):
    rows = len(m)
    columns = len(m[0])

    for row in range(rows):
        for col in range(columns):
            if m[row][col] <= 0:
                return False

    for col in range(columns):
        colsum = 0
        for row in range(rows):
            colsum += m[row][col]
        if round(colsum, 5) != 1:
            return False

    return True

def main():
    rows = eval(input("Enter the number of rows: "))
    cols = eval(input("Enter the number of columns: "))

    print(f"Enter a {rows} by {cols} matrix row by row:")
    matrix = []
    for i in range(rows):
        rowinput = input(f"Row {i + 1}: ")
        row = [eval(x) for x in rowinput.split()]
        matrix.append(row)

    if ismarkovmatrix(matrix):
        print("It is a Markov matrix!")
    else:
        print("It is not a Markov matrix!")

main()
