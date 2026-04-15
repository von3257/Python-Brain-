#5.10
numofstu = eval(input("Enter the number of students:"))

topstu = input("Enter the student name:")
topsco = eval(input("Enter the student score:"))

for i in range(numofstu - 1):
    student = input("Enter the student name:")
    score = eval(input("Enter the student score:"))

    if score > topsco:
        topstu = student
        topsco = score

print(f"The top student is {topstu}! Their score is: {topsco}")