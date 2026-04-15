#8.13
def prefix(s1, s2):
    if len(s2) < len(s1):
        smallest = len(s2)
    else:
        smallest = len(s1)
    prefix = ''
    for i in range(0, smallest):
        if s1[i] == s2[i]:
            prefix += s1[i]
        else:
            break
    return prefix

string1 = input("Enter string 1: ")
string2 = input("Enter string 2: ")
result = prefix(string1,string2)
if result:
    print("Common prefix is:", result)
else:
    print("There is no common prefix!")
