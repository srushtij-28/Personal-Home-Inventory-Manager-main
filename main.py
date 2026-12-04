from datetime import datetime
from storage import initialize_storage
from inventory_manager import (
    add_item,
    get_all_items,
    search_items,
    filter_by_category,
    update_quantity,
    update_item_details,
    get_low_stock_items,
    delete_item,
    calculate_item_value,
    get_today
)
from reports import (
    generate_inventory_summary,
    get_most_valuable_items,
    get_category_report
)


def get_positive_integer(message, allow_zero=False):
    try:
        value = int(input(message))

        if value < 0 or (value == 0 and not allow_zero):
            print("Please enter a valid positive number.")
            return None

        return value

    except ValueError:
        print("Please enter a whole number.")
        return None


def get_price(message):
    try:
        value = float(input(message))

        if value < 0:
            print("Price cannot be negative.")
            return None

        return round(value, 2)

    except ValueError:
        print("Please enter a valid price.")
        return None


def validate_date(value):
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def display_items(items):
    if not items:
        print("\nNo inventory items found.")
        return

    print("\n" + "=" * 65)
    print("                   HOME INVENTORY")
    print("=" * 65)

    for item in items:
        print(f"\nItem ID          : {item['id']}")
        print(f"Item Name        : {item['name']}")
        print(f"Category         : {item['category']}")
        print(f"Quantity         : {item['quantity']}")
        print(f"Unit Price       : ₹{item['unit_price']:.2f}")
        print(f"Total Value      : ₹{calculate_item_value(item):.2f}")
        print(f"Purchase Date    : {item['purchase_date']}")
        print(f"Purchase Location: {item['purchase_location']}")
        print(f"Minimum Stock    : {item['minimum_stock']}")

        if item["quantity"] <= item["minimum_stock"]:
            print("Stock Status     : LOW STOCK")
        else:
            print("Stock Status     : Available")

        print("-" * 65)


def add_new_item():
    print("\n--- ADD HOUSEHOLD ITEM ---")

    name = input("Enter item name: ").strip()
    category = input("Enter category: ").strip()

    if not name or not category:
        print("Item name and category are required.")
        return

    quantity = get_positive_integer("Enter quantity: ")
    if quantity is None:
        return

    unit_price = get_price("Enter price per item: ₹")
    if unit_price is None:
        return

    purchase_date = input(
        f"Enter purchase date (YYYY-MM-DD) "
        f"[Enter for {get_today()}]: "
    ).strip()

    if not purchase_date:
        purchase_date = get_today()

    if not validate_date(purchase_date):
        print("Invalid date. Use YYYY-MM-DD.")
        return

    purchase_location = input("Enter purchase location: ").strip()

    if not purchase_location:
        print("Purchase location is required.")
        return

    minimum_stock = get_positive_integer(
        "Enter minimum stock alert quantity: ",
        allow_zero=True
    )

    if minimum_stock is None:
        return

    item = add_item(
        name,
        category,
        quantity,
        unit_price,
        purchase_date,
        purchase_location,
        minimum_stock
    )

    print("\nItem added successfully!")
    print(f"Generated Item ID: {item['id']}")


def view_all_items():
    display_items(get_all_items())


def search_inventory():
    keyword = input("\nEnter item name, category or location: ").strip()

    if not keyword:
        print("Search keyword cannot be empty.")
        return

    display_items(search_items(keyword))


def filter_inventory():
    category = input("Enter category name: ").strip()

    if not category:
        print("Category cannot be empty.")
        return

    display_items(filter_by_category(category))


def change_quantity():
    print("\n--- UPDATE ITEM QUANTITY ---")

    item_id = get_positive_integer("Enter item ID: ")
    if item_id is None:
        return

    quantity = get_positive_integer("Enter new quantity: ")

    if quantity is None:
        return

    if update_quantity(item_id, quantity):
        print("Quantity updated successfully.")
    else:
        print("Item ID not found.")


def edit_item():
    print("\n--- UPDATE ITEM DETAILS ---")

    item_id = get_positive_integer("Enter item ID: ")
    if item_id is None:
        return

    name = input("Enter new item name: ").strip()
    category = input("Enter new category: ").strip()

    if not name or not category:
        print("Name and category cannot be empty.")
        return

    unit_price = get_price("Enter new unit price: ₹")
    if unit_price is None:
        return

    minimum_stock = get_positive_integer(
        "Enter new minimum stock: ",
        allow_zero=True
    )

    if minimum_stock is None:
        return

    if update_item_details(
        item_id, name, category, unit_price, minimum_stock
    ):
        print("Item details updated successfully.")
    else:
        print("Item ID not found.")


def view_low_stock():
    print("\n--- LOW STOCK ITEMS ---")
    display_items(get_low_stock_items())


def remove_item():
    print("\n--- DELETE INVENTORY ITEM ---")

    item_id = get_positive_integer("Enter item ID: ")

    if item_id is None:
        return

    confirmation = input(
        "Are you sure you want to delete this item? (y/n): "
    ).strip().lower()

    if confirmation != "y":
        print("Deletion cancelled.")
        return

    if delete_item(item_id):
        print("Item deleted successfully.")
    else:
        print("Item ID not found.")


def show_inventory_summary():
    summary = generate_inventory_summary()

    print("\n========== INVENTORY SUMMARY ==========")
    print(f"Total Products : {summary['total_products']}")
    print(f"Total Quantity : {summary['total_quantity']}")
    print(f"Total Value    : ₹{summary['total_value']:.2f}")

    print("\nCategory-wise Quantity:")

    if not summary["category_counts"]:
        print("No inventory records found.")
    else:
        for category, quantity in sorted(
            summary["category_counts"].items()
        ):
            print(f"{category}: {quantity}")

    print("\nCategory-wise Value:")

    for category, value in sorted(get_category_report().items()):
        print(f"{category}: ₹{value:.2f}")

    print("\nTop 5 Most Valuable Items:")

    valuable_items = get_most_valuable_items()

    if not valuable_items:
        print("No items found.")
    else:
        for item in valuable_items:
            print(
                f"{item['name']}: "
                f"₹{calculate_item_value(item):.2f}"
            )


def main():
    initialize_storage()

    while True:
        print("\n==========================================")
        print("        PERSONAL HOME INVENTORY MANAGER")
        print("==========================================")
        print("1. Add Household Item")
        print("2. View All Items")
        print("3. Search Items")
        print("4. Filter by Category")
        print("5. Update Item Quantity")
        print("6. Update Item Details")
        print("7. View Low Stock Items")
        print("8. Delete Item")
        print("9. Inventory Summary")
        print("10. Exit")
        print("==========================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_new_item()
        elif choice == "2":
            view_all_items()
        elif choice == "3":
            search_inventory()
        elif choice == "4":
            filter_inventory()
        elif choice == "5":
            change_quantity()
        elif choice == "6":
            edit_item()
        elif choice == "7":
            view_low_stock()
        elif choice == "8":
            remove_item()
        elif choice == "9":
            show_inventory_summary()
        elif choice == "10":
            print("\nThank you for using Home Inventory Manager!")
            break
        else:
            print("\nInvalid choice. Please select 1 to 10.")


if __name__ == "__main__":
    main()
