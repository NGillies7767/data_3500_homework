
# 2.3
grade = 91
if grade >= 90:
    print("Congratulations! Your grade of 91 earns you an A in thi course")

# 2.4
print(27.5 + 2)
print(27.5 - 2)
print(27.5 * 2)
print(27.5 / 2)
print(27.5 // 2)
print(27.5 ** 2)

# 2.5
radius = 2
pi = 3.14159
print("Diameter:", 2*radius)
print("Circumference:", 2*pi*radius)
print("Area:", pi*(radius**2))

# 2.6
i = 26
if i % 2 == 0:
    print("Integer", i, "is even.")
else:
    print("Integer", i, "is odd.")

# 2.7
if 1024 % 4 == 0:
    print("1024 is a multiple of 4.")
else:
    print("1024 is not a multiple of 4.")

if 2 % 10 == 0:
    print("2 is a multiple of 10.")
else:
    print("2 is not a multiple of 10.")

# 2.8
print("number\t square\t cube")
for i in range(6):
    print(i, "\t", i**2, "\t", i**3)