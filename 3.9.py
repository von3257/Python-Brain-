# This is code written for Chapter 3, Activity 9

import math

name = input("Enter employee's name: ")
hours = float(input("Enter hours worked: "))
hourlypay = eval(input("Enter hourly pay: "))
fedrate = eval(input("Enter federal tax withholding rate: "))
staterate = eval(input("Enter state tax withholding rate: "))

grosspay = hours * hourlypay
fedratenew = fedrate * 100
stateratenew = staterate * 100

deduction1 = grosspay * fedrate
deduction2 = grosspay * staterate
totaldeduction = deduction1 + deduction2

netpay = grosspay - totaldeduction

print(f"Employee Name: {name}")
print(f"Hours worked: {hours}")
print(f"Pay Rate: ${hourlypay}")

print(f"Gross Pay: ${grosspay}")

print("Deductions:")

print(f"\t Federal Withholding ({fedratenew}%): ${deduction1}")

deduction2 = math.floor(deduction2 * 100) / 100
print(f"\t State Withholding ({stateratenew}%): ${deduction2:.2f}")

print(f"\t Total Deduction: ${totaldeduction:.2f}")

print(f"Net Pay: ${netpay:.2f}")





