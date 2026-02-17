"""
Programming Activity 1

Create a list called "colors" and assign it with your 3 favorite colors, as strings. Write a for loop to iterate through the list and print the values 
in the list.
- Create the list and assign the values.
- For loop through the values in the list.
"""
colors = ["red", "green", "blue"]
for color in colors:
    print(color)


"""
Programming Activity 2 

Update the loop in activity 1 to not only iterate through the colors in the list, but also iterate through each character in each string.
- Nested for loop, to iterate through the characters in each color.
"""
colors = ["red", "green", "blue"]
for color in colors:
    for letter in color:
        print(letter)


"""
Programming Activity 3

Create a list that stores 10 random integers. Start with an empty list, then use the append(), and the random.randint() function to generate the list.
- Create an empty list.
- For loop 10 times and append a random number each time.
"""
from random import randint
random_ints = []
for i in range(10):
    random_ints.append(randint(1, 10))
print(random_ints)


"""
Programming Activity 4 

Using the list you generated in programming activity 3, extend your program to check if there are 2 even numbers in a row. If there are two even numbers in a row, print the numbers.
- There's a few ways to approach this, you could:
      1. use the index operator: lst[count] and lst[count+1]
      2. use slice operator: lst[count:count+2]
      3. use separate to store previous or next, and check if those are even
- No matter which way you chose you need to:
- Each iteration in the loop check if the current number and next number are both even.
"""
for i in range(len(random_ints)-1):
    value = random_ints[i]
    next_value = random_ints[i+1]
    if value%2 == 0 and next_value%2 == 0:
        print(f"Both even: {value}, {next_value}")


"""
Programming Activity 5

1. Download one year worth of stock data from yahoo finance. The instructions to do this are in the HW4 description.
2. After you have one year worth of stock data, use a for loop to iterate through the data, and calculate the average for the entire data set.
3. After you have calculated the average for the entire data set, see if you can calculate the average for the first 5 days only.  
(you will need this logic for your homework).
"""
# Open and read the lines within the file, initialize total variable
file = open("data/AAPL.2023.txt")
lines = file.readlines()
total = 0

# Add to total, then divide by length of dataset to find average
for line in lines:
    total += float(line)
avg = round(total/len(lines), 2)
print(f"The average across the dataset: ${avg}")

# Same as before, except only the first 5 days (so the first 5 values)
total = 0
for line in lines[:5]:
    total += float(line)
five_day_avg = round(total/len(lines[:5]), 2)
print(f"The average for the first 5 days only: ${five_day_avg}")


"""
Programming Activity 5.2 
This activity is a continuation from the last one and is meant to help you with your homweork.
Write a Python program to read in the stock prices from a file, into a list.
Create a list of floats from the list of strings you read in, from step 2.
Calculate the average of the first 4 days in your list.
Calculate the average of the last 4 days in your list.
In a for loop, calculate a 4 day moving average for the floats in the list.
Add logic in the for loop to implement a simple moving average 
trading strategy.
Display the profit from the strategy, after the for loop has finished.
"""
# Translate all lines in text file to floating values in prices list
prices = []
for line in lines:
    prices.append(float(line))

def avg_price(prices):
    """Returns average price of a list of prices (floats)"""
    total = 0
    for price in prices:
        total += price
    return round(total/len(prices), 2)

# Using above function, find averages for subsets of prices
four_day_avg = avg_price(prices[:4])
print(f"The average for the first 4 days only: ${four_day_avg}")

last_four_day_avg = avg_price(prices[-4:])
print(f"The average for the last 4 days only: ${last_four_day_avg}")

# Initialize variables for buying/profit
buy = 0
total_profit = 0

for i in range(len(prices)-3):
    # find avg for range of values, and set current price to index where moving avg is calculable
    mvng_avg = avg_price(prices[i:i+3])
    cur_price = round(prices[i+3], 2)
    # buy at price if less than avg
    if cur_price < mvng_avg and buy == 0:
        buy = cur_price
        print(f"Bought at ${cur_price}")
    # sell when price is greater than avg
    elif cur_price > mvng_avg and buy != 0:
        trade = round(cur_price-buy, 2)
        print(f"Sold at ${cur_price} for ${trade} profit")
        total_profit += trade
        buy = 0
print(f"Total profit: ${round(total_profit, 2)}")