from datetime import date
from storage import load_inventory, save_inventory


def add_item(name, category, quantity, unit_price,
             purchase_date, purchase_location, minimum_stock):

    inventory = load_inventory()

    item_id = max(
        (item.get("id", 0) for item in inventory),
        default=0
    ) + 1

    item = {
        "id": item_id,
        "name": name,
        "category": category,
        "quantity": quantity,
        "unit_price": round(unit_price, 2),
        "purchase_date": purchase_date,
        "purchase_location": purchase_location,
        "minimum_stock": minimum_stock
    }

    inventory.append(item)
    save_inventory(inventory)

    return item


def get_all_items():
    return sorted(
        load_inventory(),
        key=lambda item: item["id"]
    )


def search_items(keyword):
    keyword = keyword.casefold()

    return [
        item for item in get_all_items()
        if keyword in item["name"].casefold()
        or keyword in item["category"].casefold()
        or keyword in item["purchase_location"].casefold()
    ]


def filter_by_category(category):
    return [
        item for item in get_all_items()
        if item["category"].casefold() == category.casefold()
    ]


def update_quantity(item_id, new_quantity):
    inventory = load_inventory()

    for item in inventory:
        if item["id"] == item_id:
            item["quantity"] = new_quantity
            save_inventory(inventory)
            return True

    return False


def update_item_details(item_id, name, category,
                        unit_price, minimum_stock):

    inventory = load_inventory()

    for item in inventory:
        if item["id"] == item_id:
            item["name"] = name
            item["category"] = category
            item["unit_price"] = round(unit_price, 2)
            item["minimum_stock"] = minimum_stock

            save_inventory(inventory)
            return True

    return False


def get_low_stock_items():
    return [
        item for item in get_all_items()
        if item["quantity"] <= item["minimum_stock"]
    ]


def delete_item(item_id):
    inventory = load_inventory()

    updated_inventory = [
        item for item in inventory
        if item["id"] != item_id
    ]

    if len(updated_inventory) == len(inventory):
        return False

    save_inventory(updated_inventory)
    return True


def calculate_item_value(item):
    return round(item["quantity"] * item["unit_price"], 2)


def get_today():
    return date.today().isoformat()
