"""
Programming Activity 1

Write a program which can tell if a 3 digit number is a palindrome. 
 - Create a variable, which stores user input. Prompt the user to enter a 3 digit number. 
 - Convert the user input into a integer (int). To get the first digit alone, floor division by 100. 
 - To get the 3rd digit alone, modulus by 10. 
 - Check if the first digit and 3rd digit are the same. 
 - If they are the same print("palindrome!!!!"). 
 - Else print("not palindrome!")
"""
num = int(input("Input a 3 digit number: "))
if num // 100 == num % 10:
    print("palindrome!!!!")
else:
    print("not palindrome!")


"""
Programming Activity 2

Write a program which can adds up the numbers in the series:
1/2 + 1/4 + 1/8 + 1/16 + 1/32 for 1000 iterations.
create a variable for the denominator
for loop for 1000 iterations
start for loop at 1, go to 1000
variable to track the sum
What number is the result?
"""
sum = 0
for i in range(1,1001):
    sum += 1/(2**i)
print(sum)
# Sums to 1!


"""
Programming Activity 3

Write a program which determines whether a child can sit in the front seat  of a car, using the following logic:
- if a child is 12 years old or older, they can sit in the front, regardless of weight.
- if a child is 11 years old, and over 90 pounds, they can sit in the front seat.
- if a child is under 11 years old, and over 100 pounds, they can sit in the front seat
- if a child does meet the criteria above they cannot sit in the front seat.
Your program will ask the user for a child's age and weight. Use Boolean variables to store the results of the criteria above.
Use if statements and the Boolean variables created above to print a message to the user whether or not the child may sit in the front seat.
"""
age = int(input("What is the child's age? "))
wt = int(input("What is the child's weight (in pounds)? "))

crit_1 = age >= 12
crit_2 = age == 11 and wt > 90
crit_3 = age < 11 and wt > 100

if crit_1 or crit_2 or crit_3:
    print("The child can sit in the front.")
else:
    print("The child CANNOT sit in the front.")


"""
1. Write a Python program that simulates a simple ATM machine. The program should ask the user for their account balance and then offer them the following 
options in a loop:

Check Balance
Deposit Money
Withdraw Money
Quit
If the user selects "Check Balance," display their current balance. If they select "Deposit Money," ask how much they want to deposit and update the balance 
accordingly. If they select "Withdraw Money," ask how much they want to withdraw and update the balance if they have sufficient funds. If they select "Quit," 
exit the program. Make sure to use nested if statements for handling these options.
"""
balance = 0.0
while True:
    print("Welcome! Choose an option:\n"
    "\t1: Check Balance\n"
    "\t2: Deposit Money\n"
    "\t3: Withdraw Money\n"
    "\t4: Quit")
    try:
        user = int(input("Input 1-4: "))
    except:
        print("Incorrect input, please input an integer 1-4!")
        continue
    if user == 1:
        print(f"Your current balance is: ${balance:.2f}")
    elif user == 2:
        try:
            dep = float(input("Deposit amount: "))
            if dep < 0:
                raise ValueError
            balance += dep
        except:
            print("Incorrect value input, must be a positive number! Please try again.")
    elif user == 3:
        try:
            wit = float(input("Withdraw amount: "))
            if balance - abs(wit) < 0:
                print("Your card has been declined, please try again.")
            else:
                balance -= abs(wit)
        except:
            print("Incorrect value input, must be a number! Please try again.")
    elif user == 4:
        print("Thank you for your patronage!")
        break
    else:
        print("Unrecognized input, please try again.")
