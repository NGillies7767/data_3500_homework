import json
import pathlib

# define function meanReversionStrategy
#    run strategy and output buys/sells, final profit, and final percentage returns
#    return profit and returns
def meanReversionStrategy(prices: list):
    profit = 0
    returns = 0
    
    #if price < avg * .98:
    #   print("buy at: ", price)
    #elif price > avg * 1.02:
    #   print("sell at: ", price)
    #else:
    #   pass
    return [profit, returns]


# evaluates the 5-day moving avg to determine whether a stock is bought or sold
# prints each transaction, and then returns total profit and % return
def simpleMovingAverageStrategy(prices: list):
    # initalize variables to store overall profit and returns details
    profit = 0
    first_buy = 0
    bought_at = 0
    # starting at the 5th price, evaluate the moving avg
    # if the avg is less than our price, we buy
    # if the avg is greater than our bought at price, we sell and profit
    for i in range(4, len(prices)):
        price = prices[i]
        avg = sum(prices[(i-5):i])/5
        if price < avg and not bought_at:
            print(f"Buying at: ${price}")
            bought_at = price
            if not first_buy:
                first_buy = price
        elif price > avg and bought_at:
            print(f"Selling at: ${price}")
            cur_profit = price - bought_at
            print(f"Trade Profit: {cur_profit:.02f}")
            profit += cur_profit
            bought_at = 0
        else:
            pass
    # ensure there was any bought stock
    if first_buy:
        returns = profit/first_buy
    else:
        returns = 0
    # print results to output, and return total profit and % returns
    print("------------")
    print(f"Total Profit: ${profit:.02f}")
    print(f"First Buy: ${first_buy:.02f}")
    print(f"% Return: {returns*100:.02f}%\n")
    return [profit, returns]


# saves the dictionary results into results.json file in hw5 folder
def saveResults(results: dict):
   with open('hw5/results.json', 'w') as jres:
       json.dump(results, jres)


# ------------------------------------------------------------------------------- #

# list of file paths from data/hw5 directory to use as tickers
files = [stock for stock in (pathlib.Path('data/hw5')).iterdir()]

# initialize dictionary that stores prices, profits, and return %s
results = {}

# loop through the list of files/tickers, finding results from strategies and storing in results dictionary
for file in files:
    ticker = file.stem
    # store prices from each file in the results dictionary under '[file name]_prices' key
    results[f"{ticker}_prices"] = [float(price) for price in open(file, 'r').readlines()]

    # run mean reversion strategy with prices, store profit and returns in '[file name]_mr_profit/returns' keys
    print(f"{ticker} Mean Reversion Strategy Output:")
    meanRevResult = meanReversionStrategy(results[f"{ticker}_prices"])
    results[f"{ticker}_mr_profit"] = meanRevResult[0]
    results[f"{ticker}_mr_returns"] = meanRevResult[1]

    # run simple moving avg strategy with prices, store profit and returns under '[file name]_sma_profit/returns' keys
    print(f"{ticker} Simple Moving Average Strategy Output:")
    simpleMovResult = simpleMovingAverageStrategy(results[f"{ticker}_prices"])
    results[f"{ticker}_sma_profit"] = simpleMovResult[0]
    results[f"{ticker}_sma_returns"] = simpleMovResult[1]

# save stored results from above methods into results.json
saveResults(results)
