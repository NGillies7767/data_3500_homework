
## 3.4:
# 2 rows of 7 columns
for i in range(2):
    for j in range(7):
        print('@', end='')
    print()


## 3.9:
# Initialize user input and find multiple of 10 such that the digits are equivalent
user = int(input("Enter a number 7 to 10 digits: "))
d = 1
while d * 10 < user:
    d *= 10

# Print the first digit on left, remove furthest left digit, then floor divide by 10 (to be clean)
while user >= 1:
    print(user // d % 10)
    user %= d
    d //= 10


## 3.11:
# Initialize variables
gal = 0
mile = 0
n = 0
sum_mpg = 0

# If not -1, then begin cycle of asking about miles and gallons
while gal != -1:
    gal = float(input("Enter the gallons used (-1 to end): "))
    if gal != -1:
        mile = int(input("Enter the miles driven: "))
        print(f"The miles/gallon for this tank was {mile/gal}")
        sum_mpg += mile/gal
        n += 1
    else:
        # Once user enters -1, end loop and give overall avg
        # If no prior inputs are given, then just break the loop
        try:
            print(f"The overall average miles/gallon was {sum_mpg/n}")
        except:
            break


## 3.12:
# User inputs value, test the criteria for palindrome
user = int(input("Input a 5-digit integer: "))
crit_1 = user // 10000 == user % 10
crit_2 = (user // 1000) % 10 == (user % 100) // 10

# Print corresponding message
if crit_1 and crit_2:
    print(f"The number {user} is a palindrome!")
else:
    print(f"The number {user} is NOT a palindrome!")


## 3.14:
# It took 628 iterations to approximate pi to 3.14, and 2455 iterations to approximate to 3.141.

# Initiate variables
i = 0
pi = 0

# For every even i, add to pi approximation, else subtract
while pi // 0.01 != 314:
    if i % 2 == 0:
        pi += 4/(1+2*i)
    else:
        pi -= 4/(1+2*i)
    if pi // 0.01 == 314:
        i += 1
        if i % 2 == 0:
            pi += 4/(1+2*i)
        else:
            pi -= 4/(1+2*i)
    i += 1
# Record iterations to get to first approximation of pi
print(f"It took {i} iterations to approximate pi to 3.14.")

# Repeat same steps, pick up from what was left off from before to reduce computations
while pi // 0.001 != 3141:
    if i % 2 == 0:
        pi += 4/(1+2*i)
    else:
        pi -= 4/(1+2*i)
    if pi // 0.001 == 3141:
        i += 1
        if i % 2 == 0:
            pi += 4/(1+2*i)
        else:
            pi -= 4/(1+2*i)
    i += 1
s_approx = i

print(f"It took {i} iterations to approximate pi to 3.141.")


"""
# Used this script to ensure the above is giving the correct values!
pi = 0
for i in range(2455):
    if i % 2 == 0:
        pi += 4/(1+2*i)
    else:
        pi -= 4/(1+2*i)
    i += 1
    print(f"{i}: {pi}")
"""