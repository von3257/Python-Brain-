#8.7
def getnum(letter):
    letter = letter.upper()
    if letter == 'A' or letter == 'B' or letter == 'C':
        return "2"
    elif letter == 'D' or letter == 'E' or letter == 'F':
        return "3"
    elif letter == 'G' or letter == 'H' or letter == 'I':
        return "4"
    elif letter == 'J' or letter == 'K' or letter == 'L':
        return "5"
    elif letter == 'M' or letter == 'N' or letter == 'O':
        return "6"
    elif letter == 'P' or letter == 'Q' or letter == 'R' or letter == 'S':
        return "7"
    elif letter == 'T' or letter == 'U' or letter == 'V':
        return "8"
    elif letter == 'W' or letter == 'X' or letter == 'Y' or letter == 'Z':
        return "9"
    else:
        return letter

user = input("Enter a string: ")
trans = ""

for i in range(len(user)):
    trans += str(getnum(user[i]))

print(trans)
