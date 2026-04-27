import csv
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 185,
    "MSFT": 375,
    "META": 480,
    "NFLX": 605,
}
def show_available_stocks():
    print("\nAvailable Stocks:")
    print("-" * 30)
    for symbol, price in stock_prices.items():
        print(f"  {symbol:<8} ${price}")
    print("-" * 30)
def get_portfolio():
    portfolio = {}
    print("\nEnter the stocks you want to track.")
    print("Type 'done' when you're finished.\n")
    while True:
        symbol = input("Stock symbol (e.g. AAPL): ").upper().strip()
        if symbol == "DONE":
            break
        if symbol not in stock_prices:
            print(f"  '{symbol}' is not in our list. Please choose from the available stocks.\n")
            continue
        try:
            qty = int(input(f"  How many shares of {symbol}? "))
            if qty <= 0:
                print("  Please enter a number greater than 0.\n")
                continue
        except ValueError:
            print("  That's not a valid number. Try again.\n")
            continue
        if symbol in portfolio:
            portfolio[symbol] += qty
        else:
            portfolio[symbol] = qty
        print(f"  Added {qty} shares of {symbol}.\n")
    return portfolio
def show_portfolio(portfolio):
    if not portfolio:
        print("\nYour portfolio is empty.")
        return 0
    total = 0
    print("\n" + "=" * 45)
    print("         Your Stock Portfolio")
    print("=" * 45)
    print(f"  {'Stock':<8} {'Qty':>5}   {'Price':>8}   {'Value':>10}")
    print("-" * 45)
    for symbol, qty in portfolio.items():
        price = stock_prices[symbol]
        value = price * qty
        total += value
        print(f"  {symbol:<8} {qty:>5}   ${price:>7}   ${value:>9}")
    print("-" * 45)
    print(f"  {'TOTAL':>38}   ${total:>9}")
    print("=" * 45)
    return total
def save_to_txt(portfolio, total):
    with open("portfolio.txt", "w") as f:
        f.write("Stock Portfolio Summary\n")
        f.write("=" * 35 + "\n")
        f.write(f"{'Stock':<8} {'Qty':>5}   {'Price':>8}   {'Value':>10}\n")
        f.write("-" * 35 + "\n")
        for symbol, qty in portfolio.items():
            price = stock_prices[symbol]
            value = price * qty
            f.write(f"{symbol:<8} {qty:>5}   ${price:>7}   ${value:>9}\n")
        f.write("-" * 35 + "\n")
        f.write(f"Total Investment: ${total}\n")
    print("  Portfolio saved to portfolio.txt")
def save_to_csv(portfolio, total):
    with open("portfolio.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Stock", "Quantity", "Price (USD)", "Total Value (USD)"])
        for symbol, qty in portfolio.items():
            price = stock_prices[symbol]
            value = price * qty
            writer.writerow([symbol, qty, price, value])
        writer.writerow([])
        writer.writerow(["", "", "Total", total])
    print("  Portfolio saved to portfolio.csv")
def ask_to_save(portfolio, total):
    print("\nWould you like to save your portfolio?")
    print("  1. Save as .txt")
    print("  2. Save as .csv")
    print("  3. Save both")
    print("  4. Don't save")
    choice = input("\nYour choice (1/2/3/4): ").strip()
    if choice == "1":
        save_to_txt(portfolio, total)
    elif choice == "2":
        save_to_csv(portfolio, total)
    elif choice == "3":
        save_to_txt(portfolio, total)
        save_to_csv(portfolio, total)
    else:
        print("  Okay, nothing was saved.")
print("=" * 45)
print("     Welcome to Stock Portfolio Tracker")
print("=" * 45)
show_available_stocks()
portfolio = get_portfolio()
total = show_portfolio(portfolio)
if portfolio:
    ask_to_save(portfolio, total)
print("\nThanks for using the Stock Tracker. Goodbye!\n")