#8.4
def main():
    stg = input("Enter a string:")
    cha = input("Enter a character:")

    print(count(stg, cha))

def count(stg, cha):
    count = 0
    for c in stg:
        if cha == c:
            count += 1
    return count
main()