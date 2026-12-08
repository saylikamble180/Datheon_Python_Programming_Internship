"""
Stock Portfolio Performance Tracker

This program allows users to enter stock ticker symbols,
purchase prices and quantities. It fetches the latest
available stock prices, calculates portfolio performance
and saves the results to a CSV file.
"""

import csv
import yfinance as yf
from pathlib import Path 

# 1. Load stock symbols
def load_symbols():
    symbols = []

    # Read stock symbols from the CSV file.
    folder_path = Path(__file__).parent
    csv_path = folder_path / "constituents.csv"
    with open(csv_path, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            symbols.append(row["Symbol"])

    return symbols


# 2. Calculate total investment
def calculate_investment(purchase_price, quantity):
    return purchase_price * quantity


# 3. Fetch current stock price
def get_stock_price(ticker):
    try:
        stock = yf.Ticker(ticker)
        data = stock.history(period="5d")

        if data.empty:
            return None

        return data["Close"].iloc[-1]

    except Exception:
        return None


# 4. Calculate individual stock performance
def calculate_profit_loss(current_price, purchase_price, quantity):

    current_value = current_price * quantity
    total_investment = purchase_price * quantity

    # Calculate profit or loss by comparing current value with investment.
    profit_loss = current_value - total_investment

    # Calculate percentage return based on the initial investment.
    if total_investment == 0:
        return_percentage = None
    else:
        return_percentage = (profit_loss / total_investment) * 100

    return current_value, profit_loss, return_percentage


# 5. Collect portfolio details
def collect_portfolio(symbols):

    portfolio = {}

    while True:

        ticker = input("\nEnter stock ticker: ").strip().upper()

        if ticker not in symbols:
            print("Stock ticker not found!")
            continue

        try:
            purchase_price = float(input("Enter purchase price: "))
            quantity = int(input("Enter no. of shares purchased: "))

        except ValueError:
            print("Invalid input! Please enter numeric values.")
            continue

        if purchase_price <= 0 or quantity <= 0:
            print("Please enter valid price and quantity.")
            continue

        # If the same stock is added again, combine quantities
        # and calculate the weighted average purchase price.

        if ticker in portfolio:

            old_quantity = portfolio[ticker]["quantity"]
            old_price = portfolio[ticker]["purchase_price"]

            total_investment = (
                old_price * old_quantity
                + purchase_price * quantity
            )

            new_quantity = old_quantity + quantity

            average_price = total_investment / new_quantity

            portfolio[ticker] = {
                "purchase_price": average_price,
                "quantity": new_quantity
            }

        else:

            portfolio[ticker] = {
                "purchase_price": purchase_price,
                "quantity": quantity
            }

        print(f"{ticker} added successfully!")

        choice = input(
            "\nDo you want to add another stock? (yes/no): "
        ).strip().lower()

        if choice == "no":
            break

        elif choice != "yes":
            print("Invalid choice. Portfolio entry completed.")
            break

    return portfolio


# 6. Calculate overall portfolio performance
def calculate_portfolio_performance(portfolio):

    results = []

    total_investment = 0
    total_current_value = 0

    for ticker, details in portfolio.items():

        purchase_price = details["purchase_price"]
        quantity = details["quantity"]

        current_price = get_stock_price(ticker)

        # Skip stocks whose current prices could not be retrieved.
        if current_price is None:
            print(f"Unable to fetch price for {ticker}.Skipped. Try again later.")
            continue

        investment = calculate_investment(
            purchase_price, quantity
        )

        current_value, profit_loss, return_percentage = calculate_profit_loss(
            current_price, purchase_price, quantity
        )

        total_investment += investment
        total_current_value += current_value

        results.append({
            "ticker": ticker,
            "purchase_price": purchase_price,
            "quantity": quantity,
            "current_price": current_price,
            "investment": investment,
            "current_value": current_value,
            "profit_loss": profit_loss,
            "return_percentage": return_percentage
        })

    # Calculate the combined investment and current value of the portfolio.
    overall_profit_loss = total_current_value - total_investment

    if total_investment == 0:
        overall_return = None
    else:
        overall_return = (
            overall_profit_loss / total_investment
        ) * 100

    summary = {
        "total_investment": total_investment,
        "total_current_value": total_current_value,
        "overall_profit_loss": overall_profit_loss,
        "overall_return": overall_return
    }

    return results, summary


# 7. Display portfolio performance
def display_portfolio(results, summary):

    print("\n========== PORTFOLIO PERFORMANCE ==========")

    for stock in results:

        print("\n--------------------------------")
        print("Stock ticker:", stock["ticker"])
        print("Purchase price:", stock["purchase_price"])
        print("Quantity:", stock["quantity"])
        print("Current stock price:", stock["current_price"])
        print("Total investment:", stock["investment"])
        print("Current market value:", stock["current_value"])
        print("Profit/Loss:", stock["profit_loss"])

        if stock["return_percentage"] is None:
            print("Return percentage: N/A")
        else:
            print(
                "Return percentage:",
                round(stock["return_percentage"], 2), "%"
            )

    print("\n========== OVERALL SUMMARY ==========")

    print("Total investment:", summary["total_investment"])
    print("Total current value:", summary["total_current_value"])
    print("Overall profit/loss:", summary["overall_profit_loss"])

    if summary["overall_return"] is None:
        print("Overall return: N/A")
    else:
        print(
            "Overall return:",
            round(summary["overall_return"], 2), "%"
        )


# 8. Save portfolio results to CSV
def save_to_csv(results, summary):
    # Create the CSV report and write the portfolio performance data.
    folder_path = Path(__file__).parent
    csv_path = folder_path/"portfolio_summary.csv"
    with open(csv_path, "w", newline="") as file:

        fieldnames = [
            "ticker",
            "purchase_price",
            "quantity",
            "current_price",
            "investment",
            "current_value",
            "profit_loss",
            "return_percentage"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for stock in results:
            writer.writerow(stock)

        # Write the overall portfolio summary.
        writer.writerow({
        "ticker": "TOTAL",
        "investment": summary["total_investment"],
        "current_value": summary["total_current_value"],
        "profit_loss": summary["overall_profit_loss"],
        "return_percentage": summary["overall_return"]
        })

    print("\nPortfolio summary saved to portfolio_summary.csv")


# 9. Main function
def main():

    symbols = load_symbols()

    print("\n==== Stock Portfolio Performance Tracker ====")

    portfolio = collect_portfolio(symbols)

    if not portfolio:
        print("No stocks added to portfolio.")
        return

    results, summary = calculate_portfolio_performance(portfolio)

    if not results:
        print("Unable to calculate portfolio performance.")
        return

    display_portfolio(results, summary)

    save_to_csv(results, summary)


if __name__ == "__main__":
    main()

