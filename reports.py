from collections import defaultdict
from inventory_manager import get_all_items, calculate_item_value


def generate_inventory_summary():
    inventory = get_all_items()

    total_items = sum(item["quantity"] for item in inventory)

    total_value = sum(
        calculate_item_value(item)
        for item in inventory
    )

    category_counts = defaultdict(int)
    category_values = defaultdict(float)

    for item in inventory:
        category = item["category"]

        category_counts[category] += item["quantity"]
        category_values[category] += calculate_item_value(item)

    return {
        "total_products": len(inventory),
        "total_quantity": total_items,
        "total_value": round(total_value, 2),
        "category_counts": dict(category_counts),
        "category_values": {
            category: round(value, 2)
            for category, value in category_values.items()
        }
    }


def get_most_valuable_items(limit=5):
    inventory = get_all_items()

    return sorted(
        inventory,
        key=calculate_item_value,
        reverse=True
    )[:limit]


def get_category_report():
    summary = generate_inventory_summary()

    return summary["category_values"]
