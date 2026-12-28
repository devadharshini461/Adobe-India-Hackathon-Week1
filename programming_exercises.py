name = "Student"
age = 20
percentage = 85.5
is_student = True

print("1. VARIABLES AND DATA TYPES")
print(name, type(name))
print(age, type(age))
print(percentage, type(percentage))
print(is_student, type(is_student))

print("\n2. INPUT AND OUTPUT")
a = 15
b = 25
print("Sum:", a + b)

print("\n3. EVEN OR ODD")
number = 12

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

print("\n4. LARGEST OF THREE")
x, y, z = 10, 30, 20

if x > y and x > z:
    print(x)
elif y > z:
    print(y)
else:
    print(z)

print("\n5. NUMBER CHECK")
n = -5

if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")

print("\n6. FOR LOOP")
for i in range(1, 6):
    print(i)

print("\n7. WHILE LOOP")
i = 1
while i <= 5:
    print(i)
    i += 1

print("\n8. SUM OF NUMBERS")
total = 0
for i in range(1, 11):
    total += i

print("Sum:", total)

print("\nAdobe Week 1 Practice Completed")
