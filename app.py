"""
Congressional Trade Disclosure Analysis Tool - CLI Prototype (Assignment 5)

This version refactors the data structure:
- Each trade is stored as a single Python dictionary.
- All trades are stored in a global list of dictionaries.
- Menu, loop, and user experience remain the same as Assignment 4.
"""

# Global data store: list of trade dictionaries
TRADES = []  # each item is a dict with keys matching the project plan fields


def add_trade():
    """
    Prompt the user for trade details, build a dictionary representing the trade,
    and append it to the global TRADES list.
    """
    print("\n--- Add New Trade ---")

    representative = input("Representative name: ").strip()
    trade_date = input("Trade date (YYYY-MM-DD): ").strip()
    disclosure_date = input("Disclosure date (YYYY-MM-DD): ").strip()
    ticker = input("Ticker symbol (e.g., AAPL, NVDA): ").strip()
    asset_type = input("Asset type (e.g., Stock, Option, ETF): ").strip()
    transaction_type = input("Transaction type (Purchase, Sale, Exchange): ").strip()
    amount_min = input("Amount minimum (e.g., 1000): ").strip()
    amount_max = input("Amount maximum (e.g., 5000): ").strip()
    source = input("Source (e.g., API name or URL): ").strip()

    # Dictionary keys match the fields defined in the project plan
    trade = {
        "representative": representative,
        "trade_date": trade_date,
        "disclosure_date": disclosure_date,
        "ticker": ticker,
        "asset_type": asset_type,
        "transaction_type": transaction_type,
        "amount_min": amount_min,
        "amount_max": amount_max,
        "source": source,
    }

    TRADES.append(trade)
    print("\nTrade added successfully.\n")


def list_trades():
    """
    Display all trades stored in TRADES in a clear, human-readable format.
    Iterates through the global list of dictionaries.
    """
    print("\n--- List of Trades ---")

    if not TRADES:
        print("No trades have been recorded yet.\n")
        return

    for index, trade in enumerate(TRADES, start=1):
        print(f"Trade #{index}")
        print(f"  Representative:   {trade.get('representative', '')}")
        print(f"  Trade Date:       {trade.get('trade_date', '')}")
        print(f"  Disclosure Date:  {trade.get('disclosure_date', '')}")
        print(f"  Ticker:           {trade.get('ticker', '')}")
        print(f"  Asset Type:       {trade.get('asset_type', '')}")
        print(f"  Transaction Type: {trade.get('transaction_type', '')}")
        print(f"  Amount Range:     {trade.get('amount_min', '')} - {trade.get('amount_max', '')}")
        print(f"  Source:           {trade.get('source', '')}")
        print()  # blank line between trades


def show_menu():
    """Print the main menu options (same as Assignment 4)."""
    print("=== Congressional Trade Disclosure Analysis Tool ===")
    print("1) Add new trade")
    print("2) List all trades")
    print("3) Exit")


def main():
    """Main application loop (same as Assignment 4)."""
    while True:
        show_menu()
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            add_trade()
        elif choice == "2":
            list_trades()
        elif choice == "3":
            print("Exiting application. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter 1, 2, or 3.\n")


if __name__ == "__main__":
    main()