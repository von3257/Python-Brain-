# This is code written for Chapter 4, Activity 6

weight = float(input("Enter weight in pounds: "))
feet = int(input("Enter feet: "))
inches = int(input("Enter inches: "))

weightconversion = weight * 0.453592
height = feet * 12 + inches
heightconversion = height * 0.0254

bmi = weightconversion / heightconversion ** 2

print(f"Your BMI is: {round(bmi,15)}")

if bmi < 18.5:
    print("You are underweight.")
elif bmi < 25:
    print("You are normal.")
elif bmi < 30:
    print("You are overweight.")
else:
    print("You are obese.")

