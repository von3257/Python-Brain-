#5.2
print("Addition Quiz: 10 Questions. Get Ready!")

import random
import time

corans = 0
questcnt = 0
numbofquest = 10

starttime = time.time()

while questcnt < numbofquest:
    num1 = random.randint(1, 15)
    num2 = random.randint(1, 15)

    if num1 < num2:
        num1, num2 = num2, num1

    answer = eval(input("What is " + str(num1) + "+" + str(num2) + "?"))

    if num1 + num2 == answer:
        print("Correct!")
        corans += 1
    else:
        print(f"Incorrect!\n{num1} + {num2} is {num1 + num2}")

    questcnt += 1

endtime = time.time()
testtime = int(endtime - starttime)

print("Correct answers:", correctanswers, "out of", numberofquestions, "\nTest time:", testtime, "seconds")