# This is code written for Chapter 14, Activity 11

def main():
    filename = input("Enter the text filename: ")
    try:
        with open(filename, 'r') as file:
            text = file.read()
    except FileNotFoundError:
        print("File not found.")
        return

    vowels = set('aeiouAEIOU')
    vowelcount = 0
    consonantcount = 0

    for character in text:
        if character.isalpha():
            if character in vowels:
                vowelcount += 1
            else:
                consonantcount += 1

    print(f"Number of vowels: {vowelcount}")
    print(f"Number of consonants: {consonantcount}")

main()
