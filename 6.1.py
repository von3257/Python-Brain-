# This is code written for Chapter 6, Activity 1

# Math: pentagonal numbers) A pentagonal number is defined as n(3n - 1)/2
# for n = 1,2, ..., and so on. So, the first few numbers are 1, 5, 12, 22, ....
# Write a function with the following header that returns a
# pentagonal number:
# def getPentagonalNumber(n):
# Write a test program that uses this function to display the first 100 pentagonal
# numbers with 10 numbers on each line.

def getPentagonalNumber(n):
    return n * (3 * n - 1) // 2
def main():
    for n in range(1, 101):
        print(getPentagonalNumber(n), end = "\t")
        if n % 10 == 0:
            print()

main()