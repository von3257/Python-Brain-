# This is code written for Chapter 14, Activity 3

import keyword

def main():
    filename = input("Enter a Python source code filename: ")

    try:
        with open(filename, 'r') as file:
            text = file.read()
    except FileNotFoundError:
        print("File not found.")
        return

    for ch in ".,;:()[]{}'\"":
        text = text.replace(ch, ' ')
    words = text.split()

    counts = {}
    for w in words:
        if w in keyword.kwlist:
            counts[w] = counts.get(w, 0) + 1

    for k, v in counts.items():
        print(f"{k}: {v}")

main()

