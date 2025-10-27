"""
A simple inventory management system.
Handles adding, removing, and reporting stock items.
"""
import json
from datetime import datetime


def add_item(stock, item, qty, logs=None):
    """Adds a specified quantity of an item to the stock data."""
    if logs is None:
        logs = []

    if not isinstance(item, str) or not isinstance(qty, int):
        print(f"Error: Invalid type for item ({type(item)}) or quantity ({type(qty)}).")
        return stock, logs

    stock[item] = stock.get(item, 0) + qty
    logs.append(f"{datetime.now()}: Added {qty} of {item}")
    return stock, logs


def remove_item(stock, item, qty):
    """Removes a specified quantity of an item from the stock data."""
    try:
        if stock[item] - qty <= 0:
            del stock[item]
        else:
            stock[item] -= qty
    except KeyError:
        print(f"Warning: Item '{item}' not found in stock. Nothing removed.")
    return stock


def get_qty(stock, item):
    """Returns the quantity of a specific item."""
    return stock.get(item, 0)


def load_data(file="inventory.json"):
    """Loads inventory data from a JSON file."""
    try:
        with open(file, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_data(stock, file="inventory.json"):
    """Saves inventory data to a JSON file."""
    with open(file, "w", encoding="utf-8") as f:
        json.dump(stock, f, indent=4)


def print_data(stock):
    """Prints a report of all items and their quantities."""
    print("\n--- Items Report ---")
    for item, qty in stock.items():
        print(f"{item} -> {qty}")
    print("--------------------\n")


def check_low_items(stock, threshold=5):
    """Returns a list of items with quantities below a threshold."""
    return [item for item, qty in stock.items() if qty < threshold]


def main():
    """Main function to run the inventory management script."""
    # Initialize stock data by loading from a file or starting fresh
    stock_data = load_data()
    all_logs = [] # In a real app, you might load these too

    stock_data, all_logs = add_item(stock_data, "apple", 10, all_logs)
    stock_data, all_logs = add_item(stock_data, "banana", 5, all_logs)
    stock_data, all_logs = add_item(stock_data, "orange", 8, all_logs)

    # Example of invalid types being handled
    stock_data, all_logs = add_item(stock_data, 123, "ten", all_logs)

    stock_data = remove_item(stock_data, "apple", 3)
    stock_data = remove_item(stock_data, "grape", 1) # Item not in stock

    print_data(stock_data)

    print(f"Apple stock: {get_qty(stock_data, 'apple')}")
    print(f"Low items: {check_low_items(stock_data)}")

    save_data(stock_data)


if __name__ == "__main__":
    main()
