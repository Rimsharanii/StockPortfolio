# Stock Portfolio Tracker
# CodeAlpha Python Internship – Task 2

def stock_tracker():
    # Hardcoded stock prices
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 140,
        "MSFT": 330
    }

    print("===== Stock Portfolio Tracker =====")
    print("Available stocks:", ", ".join(stock_prices.keys()))

    # Take stock name input
    stock_name = input("Enter stock symbol: ").upper()

    if stock_name not in stock_prices:
        print("Error: Stock not available.")
        return

    # Take quantity input
    try:
        quantity = int(input("Enter quantity: "))
        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return
    except ValueError:
        print("Error: Please enter a valid number.")
        return

    # Calculate total investment
    price_per_share = stock_prices[stock_name]
    total_value = price_per_share * quantity

    # Display result
    print("\n----- Investment Summary -----")
    print(f"Stock Name       : {stock_name}")
    print(f"Price per Share  : ${price_per_share}")
    print(f"Quantity         : {quantity}")
    print(f"Total Investment : ${total_value}")

    # Save result to file
    with open("portfolio.txt", "a") as file:
        file.write(
            f"Stock: {stock_name}, "
            f"Price: ${price_per_share}, "
            f"Quantity: {quantity}, "
            f"Total: ${total_value}\n"
        )

    print("\nPortfolio details saved to portfolio.txt")


# Run the program
stock_tracker()
