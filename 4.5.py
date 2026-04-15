# This is code written for Chapter 4, Activity 5

weekdays = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

today = int(input("Enter today's day (0-6): "))

futuredays = int(input("Enter the number of days elapsed since today: "))

newday = (today + futuredays) % 7

print(f"Today is {weekdays[today]} and the future day is {weekdays[newday]}!")