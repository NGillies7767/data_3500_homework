
"""
Programming Activity 1

 1. make a variable called apple_price (set it to whatever you want)
 2. make a variable called number_purchased (set it to whatever you want)
 3. make a variable called tax and set it equal to 1.07
 4. make a variable, total_bill and calculate it by: total_bill = apple_price * number_purchased * tax
 5. print clearly and cleanly how many apples were purchased and the total_bill
 6. add a check before the final print statement to see if total_bill is equal to 0.  If so, print a message to the user to check their inputs.
"""
# Activity 1 solution:
apple_price = 5
number_purchased = 10
tax = 1.07
total_bill = apple_price * number_purchased * tax
if total_bill == 0:
    print("The total bill is zero, buy something!")
else:
    print("In total, you purchased", number_purchased, "apples, which is $" + str(total_bill))


"""
Programming Activity 2

Write a program that asks the user how old they are, and what age they would like to live to. Calculate how long they have left to live (approximately), and then print a friendly message telling the user how long they have to 
live.
"""
# Activity 2 solution:
user_age = int(input("How old are you? "))
user_desiredAge = int(input("How long would you like to live for? "))
print("You have", user_desiredAge-user_age, "years left.")


"""
Programming Activity 3

Write a program that gets a user's score in this class, as a percentage i.e. 90 or 95. Write an if statement that checks to see if
their score is equal to or greater than 93.  If so, print "Congratulations you got an A" else print "Congratulations, you still
learned a ton!!!!"
"""
# Activity 3 solution:
score = int(input("Input your percent score for class: "))
if score >= 93:
    print("Congratulations you got an A")
else:
    print("Congratulations, you still learned a ton!!!!")


# WHAT DOES THIS CODE DO? Create the variables x = 2 and y = 3, then determine what each of the following statements displays:
# Activity 4 solution:
x = 2
y = 3
# displays the value of x
print('x =', x)
# finds the sum of 2x
print('Value of', x, '+', x, 'is', (x + x))
# just prints 'x ='
print('x =')
# adds x and y together, and sandwiches 'x ='
print((x + y), 'x =', (y + x))


"""
Write a Python function that takes input from the user for three numbers, compares them using dynamic typing, 
and outputs the smallest and largest numbers. Then, if the largest number is divisible by 2, print the range 
between the smallest and largest numbers. If the largest number is not divisible by 2, print whether the 
smallest number is within the range of 0 to 10.
"""
# Activity 5 solution:
# retrieve inputs from users, assume integer values?
num_1 = int(input("Input the first number: "))
num_2 = int(input("Input the second number: "))
num_3 = int(input("Input the third number: "))
l_num = max(num_1, num_2, num_3)
s_num = min(num_1, num_2, num_3)

# print smallest/largest numbers, then print info based on divisibility of largest number
print("Smallest number:", s_num)
print("Largest number:", l_num)

if l_num % 2 == 0:
    print("Range between smallest and largest number:", l_num-s_num)
else:
    print("Is the smallest number between 0 and 10:", bool(s_num > 0 and s_num < 10))


