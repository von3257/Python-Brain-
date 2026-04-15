# This is code written for Chapter 14, Activity 2

def main():
    s = input("Enter the numbers: ").strip()
    numbers = [eval(x) for x in s.split()]  # convert input safely

    counts = {}  # dictionary to store occurrences
    for number in numbers:
        counts[number] = counts.get(number, 0) + 1

    max_count = max(counts.values())

    print("The numbers with the most occurrence are ", end="")
    for num, count in counts.items():
        if count == max_count:
            print(num, end=" ")

main()
