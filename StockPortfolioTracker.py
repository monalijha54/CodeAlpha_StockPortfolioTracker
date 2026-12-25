"""
==============================================================
 CodeAlpha - Python Programming Internship
 Task 2 : Stock Portfolio Tracker
==============================================================
 Goal:
   Build a simple stock tracker that calculates the total
   investment based on manually defined stock prices.

 Features:
   1. Shows a hardcoded dictionary of stock prices.
   2. Lets the user enter stock names and quantities.
   3. Calculates the investment for each stock and the total.
   4. Saves the final portfolio report to a CSV file.

 Key concepts used:
   dictionary, input/output, basic arithmetic, file handling

 Run:
   python StockPortfolioTracker.py
==============================================================
"""

import csv
import os

# ------------------------------------------------------------
# Hardcoded stock prices: { "stock name": price per share (USD) }
# You can add or change stocks here.
# ------------------------------------------------------------
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 420,
    "GOOG": 175,
    "AMZN": 185,
    "NFLX": 650,
}

# The CSV file is always saved in the same folder as this script.
CSV_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "portfolio.csv")

LINE = "=" * 46
THIN_LINE = "-" * 46


def show_stock_prices():
    """Show all available stocks along with their price per share."""
    print("\nAvailable stocks (price per share):")
    print(THIN_LINE)
    for stock, price in STOCK_PRICES.items():
        print(f"  {stock:<6} ${price:>10,.2f}")
    print(THIN_LINE)


def get_portfolio():
    """
    Ask the user for stock names and quantities.
    Returns a dictionary: { stock_name: total_quantity }
    """
    portfolio = {}

    print("\nEnter the stocks you want to add (type 'done' to finish).")

    while True:
        # ---------- stock name ----------
        try:
            stock = input("\nStock name (or 'done' to finish): ").strip().upper()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if stock in ("", "DONE", "EXIT", "QUIT", "Q"):
            break

        if stock == "LIST":
            show_stock_prices()
            continue

        if stock not in STOCK_PRICES:
            print(f"'{stock}' is not available. Please choose from the stocks listed above.")
            continue

        # ---------- quantity ----------
        while True:
            try:
                quantity_text = input(f"Quantity of {stock} (blank to cancel): ").strip()
            except (EOFError, KeyboardInterrupt):
                print()
                return portfolio

            if quantity_text == "":
                print(f"Cancelled {stock}.")
                break

            try:
                quantity = int(quantity_text)
            except ValueError:
                print("Invalid quantity! Please enter a whole number (e.g. 5).")
                continue

            if quantity <= 0:
                print("Quantity must be a positive number (1 or more).")
                continue

            # Add the quantity (if the same stock is entered again, quantities are combined)
            portfolio[stock] = portfolio.get(stock, 0) + quantity
            cost = STOCK_PRICES[stock] * quantity
            print(f"Added {quantity} share(s) of {stock} = ${cost:,.2f}")
            break

    return portfolio


def display_portfolio(portfolio):
    """Print a neat summary table and return the total investment value."""
    print("\n" + LINE)
    print("            YOUR PORTFOLIO SUMMARY")
    print(LINE)
    print(f"{'Stock':<8}{'Price ($)':>12}{'Qty':>8}{'Investment ($)':>18}")
    print(THIN_LINE)

    total = 0
    for stock, quantity in portfolio.items():
        price = STOCK_PRICES[stock]
        investment = price * quantity
        total += investment
        print(f"{stock:<8}{price:>12,.2f}{quantity:>8}{investment:>18,.2f}")

    print(THIN_LINE)
    print(f"{'TOTAL':<8}{'':>12}{'':>8}{total:>18,.2f}")
    print(LINE)

    return total


def save_to_csv(portfolio, total):
    """Save the portfolio report to a CSV file. Returns the file path."""
    try:
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            # Header row
            writer.writerow(["Stock", "Price (USD)", "Quantity", "Investment (USD)"])

            # One row per stock
            for stock, quantity in portfolio.items():
                price = STOCK_PRICES[stock]
                writer.writerow([stock, f"{price:.2f}", quantity, f"{price * quantity:.2f}"])

            # Final total row
            writer.writerow(["TOTAL", "", "", f"{total:.2f}"])

        return CSV_FILE
    except OSError as error:
        print(f"\nCould not save the CSV file: {error}")
        return None


def main():
    print(LINE)
    print("           STOCK PORTFOLIO TRACKER")
    print(LINE)

    show_stock_prices()
    portfolio = get_portfolio()

    if not portfolio:
        print("\nNo stocks were added. Nothing to save. Goodbye!")
        return

    total = display_portfolio(portfolio)

    saved_path = save_to_csv(portfolio, total)
    if saved_path:
        print(f"\nPortfolio saved to CSV file:\n{saved_path}")


if __name__ == "__main__":
    main()
