# This is code written for Chapter 14, Activity 10

import random
def main():
    dictionary = {"Alabama":"Montgomery", "Alaska":"Juneau", "Arizona":"Phoenix",
        "Arkansas":"Little Rock", "California":"Sacramento", "Colorado":"Denver",
        "Connecticut":"Hartford", "Delaware":"Dover", "Florida":"Tallahassee",
        "Georgia":"Atlanta", "Hawaii":"Honolulu", "Idaho":"Boise",
        "Illinois":"Springfield", "Indiana":"Indianapolis", "Iowa":"Des Moines",
        "Kansas":"Topeka", "Kentucky":"Frankfort", "Louisiana":"Baton Rouge",
        "Maine":"Augusta", "Maryland":"Annapolis", "Massachusettes":"Boston",
        "Michigan":"Lansing", "Minnesota":"Saint Paul", "Mississippi":"Jackson",
        "Missouri":"Jefferson City", "Montana":"Helena", "Nebraska":"Lincoln",
        "Nevada":"Carson City", "New Hampshire":"Concord", "New Jersey":"Trenton",
        "New York":"Albany", "New Mexico":"Santa Fe", "North Carolina":"Raleigh",
        "North Dakota":"Bismark", "Ohio":"Columbus", "Oklahoma":"Oklahoma City",
        "Oregon":"Salem", "Pennslyvania":"Harrisburg", "Rhode Island":"Providence",
        "South Carolina":"Columbia", "South Dakota":"Pierre", "Tennessee":"Nashville",
        "Texas":"Austin", "Utah":"Salt Lake City", "Vermont":"Montpelier",
        "Virginia":"Richmond", "Washington":"Olympia", "West Virginia":"Charleston",
        "Wisconsin":"Madison", "Wyoming":"Cheyenne"}
    correctcount = 0

    states = list(dictionary.keys())
    random.shuffle(states)

    for state in states:
        capital = input(f"What is the capital of {state}? ").strip()
        if capital.lower() == dictionary[state].lower():
            print("Correct!")
            correctcount += 1
        else:
            print(f"The correct answer is {dictionary[state]}!")

    print(f"You have {correctCount} correct guesses!")

main()
