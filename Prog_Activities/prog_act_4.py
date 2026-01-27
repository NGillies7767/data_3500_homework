from datetime import date
import random
import math

"""
Programming Activity 1

Write a program that asks the user the year they were born. Display a message telling the user what generation they belong to based on the following rules/years:
 - Zoomer 1997
 - Millennial 1981
 - Gen X 1965
 - Baby Boomer 1946
"""
# Activity 1 solution:
year = int(input("What year were you born? "))
if year >= 1997:
    gen = "zoomer"
elif year >= 1981:
    gen = "millennial"
elif year >= 1965:
    gen = "gen x"
elif year >= 1946:
    gen = "baby boomer"
else:
    gen = "indeterminable"
print(f"You are part of the generation: {gen}!")


"""
Programming Activity 2:

Write a program which asks the user their age, then using a while loop displays the year they were born, using the following rules:
 - continue the loop while age is greater than 1
 - print each time "you were alive in year: " current_year
 - decrease age and current_year by one each time
 - add an else saying "you were born in year: " current_year
"""
# Activity 2 solution:
age = int(input("What is your age? "))
current_year = date.today().year
while age > 1:
    print(f"you were alive in year: {current_year}")
    age -= 1
    current_year -= 1
else:
    current_year -= 1
    print(f"you were born in year: {current_year}")


"""
Programming Activity 3

Write a program that prints all the multiples of 5, from 5 to 95 using a for loop. 
"""
# Activity 3 solution:
for i in range(5,100,5):
    print(i)


"""
Programming Activity 4

Write a program that prints all the multiples of 5, from 5 to 95 using a while loop.
"""
# Activity 4 solution:
mult = 5
while mult < 100:
    print(mult)
    mult += 5


"""
Write in pseudocode and then in Python a program that simulates a guessing game. The program should randomly choose a number between 1 and 100. The user must guess the number, and the program will tell the user if their guess is too high, too low, or correct. The game should continue until the user guesses the correct number or chooses to quit. The program should also keep track of how many guesses the user made.

"""
# Activity 5 solution:
"""
Pseudocode:

initiate random number
initiate guess counter
initiate guess from user

while guess != random number
    add to guess counter
    if guess > random number
        print too high
    else:
        print too low
    ask for guess from user
else:
    print congratulations message
"""
count = 0
guess = int(input("Guess the integer between 1-100: "))
rand_num = random.randint(1, 100)
while guess != rand_num:
    count += 1
    if guess > rand_num:
        print("Guess is too high!")
    else:
        print("Guess is too low!")
    guess = int(input("Guess the integer between 1-100: "))
else:
    print(f"Correct! The random number was {rand_num}. It took you {count} tries to guess the correct value!")

