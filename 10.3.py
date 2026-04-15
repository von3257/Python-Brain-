# This is code written for Chapter 10, Activity 3

def main():
    numbers = (input("Enter integers between 1 and 100: "))
    numbers = [eval(x) for x in numbers.split()]

    occurs = {}

    for num in numbers:
        if 1 <= num <= 100:
            occurs[num] = occurs.get(num,0) + 1

    for num in sorted(occurs):
        times = "time" if occurs[num] == 1 else "times"
        print(f"{num} occurs {occurs[num]} {times}")

main()