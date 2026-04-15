# This is code written for Chapter 1, Activity 11

currentpopulation = 312032486
print(f"The current population is {currentpopulation}.")

hoursinday = 24
minutesinhour = 60
secondsinminute = 60
daysinyear = 365

secondsinyear = daysinyear * hoursinday * secondsinminute * minutesinhour

annualbirths = secondsinyear // 7
annualdeaths = secondsinyear // 13
annualimmigration = secondsinyear // 45

print("Based on the US Census Bureau population projections;")
print(f"there will be {annualbirths} births per year,")
print(f"{annualdeaths} deaths per year,")
print(f"and {annualimmigration} new immigrates in the United States.")

year1population = currentpopulation + annualbirths - annualdeaths + annualimmigration
year2population = year1population + annualbirths - annualdeaths + annualimmigration
year3population = year2population + annualbirths - annualdeaths + annualimmigration
year4population = year3population + annualbirths - annualdeaths + annualimmigration
year5population = year4population + annualbirths - annualdeaths + annualimmigration

print("The predictions for the US population are projected for the next 5 years:")
print("In the next year, the population will be",year1population)
print("In the next 2 years, the population will be ",year2population)
print("In the next 3 years, the population will be ",year3population)
print("In the next 4 years, the population will be",year4population)
print("By year 5, the population will be",year5population)


