#8.11
def rev(m):
    result = " "
    for i in range(len(m) -1,-1,-1):
        result += m[i]
    return result

def main():
    m = input("Enter a string:")
    print("Reverse:", reverse(m))

main()