# This is code written for Chapter 11, Activity 2

def summajordiagonal(m):
    total = 0
    for i in range(len(m)):
        total += m[i][i]
    return total

def main():
    matrix = []
    for i in range(4):
        s = input(f"Enter a 4-by-4 matrix row {i+1}: ")
        items = s.split()
        row = [eval(x) for x in items]
        if len(row) != 4:
            print("Error! Each row must have exactly 4 numbers.")
            return
        matrix.append(row)

    diagonal_sum = summajordiagonal(matrix)
    print(f"Sum of the elements in the major diagonal is {diagonal_sum}")

main()
