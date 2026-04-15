#6.12
def main():
    printchars('1', 'Z', 10)

def printchars(ch1, ch2, numperline):
    count = 1
    for i in range(ord(ch1), ord(ch2) + 1):
        if count % numperline == 0:
            print(chr(i))
        else:
            print(chr(i), end = "")
        count += 1
main()