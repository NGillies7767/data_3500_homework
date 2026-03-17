
# Open the file, read the lines, and add to list full of prices
tsla = open("data/TSLA.txt")
prices = tsla.readlines()
tsla_prices = []

for price in prices:
    price = round(float(price), 2)
    tsla_prices.append(price)

# Initiate global variables
total_profit = 0
first_buy = 0
in_market = False # determines if we have bought already
is_first_buy = True

for i in range(len(tsla_prices)-5):
    # Find current price and 5-day moving avg
    cur_price = tsla_prices[i+5]
    mvng_avg = sum(tsla_prices[i:i+5])/5
    # Determine whether we can and should buy, sell, or skip
    if cur_price < mvng_avg * 0.98 and not in_market:
        buy = cur_price
        print("----------------")
        print(f"bought at: ${buy:.2f}")
        in_market = True
        # Record the first buy-in
        if is_first_buy:
            first_buy = cur_price
            is_first_buy = False
    elif cur_price > mvng_avg * 1.02 and in_market:
        # Find profit, add to total profit
        sell = cur_price
        print(f"selling at: ${sell:.2f}")
        cur_profit = round(sell - buy, 2)
        total_profit += cur_profit
        print(f"trade profit: ${cur_profit:.2f}")
        in_market = False
    else:
        continue

# Print profit, and compare to our initial buy-in
total_profit = round(total_profit, 2)
final_profit_percent = (total_profit/first_buy)*100

print("----------------")
print(f"First buy-in: ${first_buy}")
print(f"Total profit: ${total_profit}")
print(f"Final profit %: {final_profit_percent:.4}%")