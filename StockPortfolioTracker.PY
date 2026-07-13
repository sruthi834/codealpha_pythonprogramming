# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 150,
    "MSFT": 320,
    "AMZN": 140
}

total = 0

while True:
    stock = input("Enter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock in stock_prices:
        qty = int(input("Enter quantity: "))
        value = stock_prices[stock] * qty
        total += value
        print(f"{stock} = ${value}")
    else:
        print("Stock not available.")

print("\nTotal Investment Value = $", total)

with open("portfolio.txt", "w") as file:
    file.write(f"Total Investment Value = ${total}")

print("Portfolio saved to portfolio.txt")