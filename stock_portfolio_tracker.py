import csv

# Stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = []
total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")
print("\nAvailable Stocks:")

for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

while True:
    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Invalid stock name. Try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue

    price = stock_prices[stock_name]
    investment = price * quantity

    portfolio.append([stock_name, price, quantity, investment])
    total_investment += investment

    print("Stock added successfully!")

# Display portfolio
print("\n===== YOUR PORTFOLIO =====")

for item in portfolio:
    print(f"{item[0]} | Price: ${item[1]} | "
          f"Quantity: {item[2]} | Value: ${item[3]}")

print(f"\nTotal Investment: ${total_investment}")

# Save portfolio to CSV
with open("portfolio.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Stock", "Price", "Quantity", "Investment"])

    writer.writerows(portfolio)

    writer.writerow(["", "", "Total", total_investment])

print("\nPortfolio saved successfully!")
