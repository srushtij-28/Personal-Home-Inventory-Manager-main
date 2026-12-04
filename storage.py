import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
INVENTORY_FILE = DATA_DIR / "inventory.json"


def initialize_storage():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not INVENTORY_FILE.exists():
        save_inventory([])


def load_inventory():
    initialize_storage()

    try:
        with INVENTORY_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Inventory data must be a list.")

        return data

    except (json.JSONDecodeError, OSError, ValueError):
        print("Warning: Inventory file could not be read.")
        return []


def save_inventory(inventory):
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    temporary_file = INVENTORY_FILE.with_suffix(".tmp")

    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(inventory, file, indent=4)

    temporary_file.replace(INVENTORY_FILE)
