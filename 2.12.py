# This is code written for Chapter 2, Activity 12

# (Print a table) Write a program that
# displays the following table:

headers = ["a", "b", "a ** b"]

print(f"{headers[0]:<5} {headers[1]:<5} {headers[2]:<5}")

# row 1
a = 1
b = 2
result = 1
print(f"{a:<5} {b:<5} {result:<5}")

# row 2
a = 2
b = 3
result = 8
print(f"{a:<5} {b:<5} {result:<5}")

# row 3
a = 3
b = 4
result = 81
print(f"{a:<5} {b:<5} {result:<5}")

# row 4
a = 4
b = 5
result = 1024
print(f"{a:<5} {b:<5} {result:<5}")

# row 5
a = 5
b = 6
result = 15625
print(f"{a:<5} {b:<5} {result:<5}")
