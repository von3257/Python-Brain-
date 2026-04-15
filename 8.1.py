#8.1
ssn = input("Enter an SSN (ddd-dd-dddd) ")

if len(ssn) == 11 and ssn[3] == '-' and ssn[6] == '-' and ssn[:3].isdigit() and ssn [4:6].isdigit() and ssn [7:].isdigit():
    print("Valid SSN")
else:
    print("Invalid SSN")