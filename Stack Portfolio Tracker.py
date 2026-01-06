# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330
}

total_investment = 0
portfolio = []

# Display stock names
print("Available Stock Names:")
for stock in stock_prices:
    print("-", stock)

print()

while True:
    stock = input("Enter stock name (or 'done' to finish): ").upper()
    if stock == "DONE":
        break

    if stock in stock_prices:
        quantity = int(input(f"Enter quantity of {stock}: "))
        price = stock_prices[stock]
        investment = price * quantity
        total_investment += investment

        portfolio.append([stock, quantity, price, investment])
    else:
        print("Stock not available.")

print("\n--- Investment Summary ---")
for item in portfolio:
    print(f"Stock: {item[0]}, Quantity: {item[1]}, Price: {item[2]}, Value: {item[3]}")

print("Total Investment Value:", total_investment)

# Save to file
save = input("\nDo you want to save the result? (yes/no): ").lower()
if save == "yes":
    with open("stock_portfolio.txt", "w") as file:
        file.write("Stock, Quantity, Price, Investment\n")
        for item in portfolio:
            file.write(f"{item[0]}, {item[1]}, {item[2]}, {item[3]}\n")
        file.write(f"\nTotal Investment: {total_investment}")

    print("\n✅ Result is saved successfully in 'stock_portfolio.txt'")
else:
    print("\n❌ Result not saved")

# Exit option
input("\nPress Enter to exit...")
print("Program exited successfully.")
