stock_prices = {
    "APPLE": 180,
    "TESLA": 250,
    "GOOGLE": 140,
    "MICROSOFT": 320,
    "CODEALPHA": 500
}

total_investment = 0
portfolio = {}

print("Stock Portfolio Tracker")
print("Available stocks:", ", ".join(stock_prices.keys()))

while True:
    stock = input("Enter stock name (or 'done' to finish): ").upper()
    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available.")
        continue

    quantity = int(input("Enter quantity: "))
    investment = stock_prices[stock] * quantity

    if stock in portfolio:
        portfolio[stock] += investment
    else:
        portfolio[stock] = investment

    total_investment += investment

print("\nPortfolio Summary:")
for stock, value in portfolio.items():
    print(stock, ": Rs", value)

print("Total Investment: Rs", total_investment)

with open("portfolio.txt", "a") as file:
    file.write("\nStock Portfolio Summary\n")
    for stock, value in portfolio.items():
        file.write("{} : Rs {}\n".format(stock, value))
    file.write("Total Investment: Rs {}".format(total_investment))

