# This is code written for Chapter 6, Activity 12

# (Display characters) Write a function that prints
# characters using the following header:
# def printChars(ch1, ch2, numberPerLine):
# This function prints the characters between ch1 and ch2
# with the specified numbers per line.
# Write a test program that prints ten characters
# per line from 1 to Z.

def main():
    printchars('1','Z',10)

def printchars(ch1, ch2, numberperline):
    count = 1
    for i in range(ord(ch1), ord(ch2) + 1):
        if count % numberperline == 0:
            print(chr(i))
        else:
            print(chr(i), end = "")
        count += 1

main()
