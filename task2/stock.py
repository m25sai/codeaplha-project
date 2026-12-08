stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 130,
}

print("===== STOCK PORTFOLIO TRACKER =====")
print("Available stocks and prices:")
for name, price in stock_prices.items():
    print(f"  {name}: ${price}")
print("\nEnter stock names and quantities. Type 'done' when finished.")

portfolio = {}  # stock name -> quantity

while True:
    name = input("\nStock name: ").strip().upper()

    if name == "DONE":
        break

    if name not in stock_prices:
        print("Stock not found. Please choose from the list above.")
        continue

    qty_text = input("Quantity: ").strip()
    if not qty_text.isdigit() or int(qty_text) <= 0:
        print("Please enter a whole number greater than 0.")
        continue

    # Add to existing quantity if the stock was entered before
    portfolio[name] = portfolio.get(name, 0) + int(qty_text)
    print(f"Added {qty_text} share(s) of {name}.")

# Calculate and display results
if not portfolio:
    print("\nNo stocks entered.")
else:
    total = 0
    lines = []
    lines.append("===== PORTFOLIO SUMMARY =====")
    for name, qty in portfolio.items():
        value = stock_prices[name] * qty
        total += value
        lines.append(f"{name}: {qty} x ${stock_prices[name]} = ${value}")
    lines.append(f"Total investment value: ${total}")

    print()
    for line in lines:
        print(line)

    # Optional: save the result to a text file
    save = input("\nSave result to a file? (yes/no): ").strip().lower()
    if save == "yes":
        with open("portfolio.txt", "w") as f:
            f.write("\n".join(lines) + "\n")
        print("Saved to portfolio.txt")