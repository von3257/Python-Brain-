# This is code written for Chapter 11, Activity 5

def addmatrix(a,b):
    rows = len(a)
    columns = len(a[0])
    result = []

    for row in range(rows):
        newrow = []
        for col in range(columns):
            newrow.append(a[row][col] + b[row][col])
        result.append(newrow)
    return result

def main():
    rows = eval(input("Enter the number of rows: "))
    columns = eval(input("Enter the number of columns: "))

    print("Enter the first matrix: ")
    matrix1 = []
    for row in range(rows):

        newrow = []
        for col in range(columns):
            value = (input(f"Enter element at row {row + 1}, column {col + 1}: "))
            newrow.append(value)
        matrix1.append(newrow)

    print("Enter the second matrix: ")
    matrix2 = []
    for row in range(rows):
        newrow = []
        for col in range(columns):
            value = (input(f"Enter element at row {row + 1}, column {col + 1}: "))
            newrow.append(value)
        matrix2.append(newrow)

    result = addmatrix(matrix1, matrix2)

    print("The matrices are added as follows: ")
    for row in range(rows):
        print(" ".join(str(x) for x in matrix1[row]), end="   ")
        print("+", end="   ")
        print(" ".join(str(x) for x in matrix2[row]), end="   ")
        print("=   ", end="")
        print(" ".join(str(x) for x in result[row]))

main()