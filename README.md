# Personal Home Inventory Manager

A Python command-line application for managing household inventory, tracking item quantities and calculating inventory value.

## Features

- Add household items.
- Generate unique item IDs.
- Store item purchase information.
- View all inventory records.
- Search items by name, category or location.
- Filter items by category.
- Update item quantities.
- Update item details.
- Delete inventory items.
- Identify low-stock items.
- Calculate total inventory value.
- Generate category-wise reports.
- Display the five most valuable items.

## Technologies Used

- Python 3
- JSON
- File Handling
- Functions
- Modules
- Exception Handling
- Date and Time

## Project Structure

```text
Personal_Home_Inventory_Manager/
│
├── main.py
├── inventory_manager.py
├── storage.py
├── reports.py
├── requirements.txt
├── .gitignore
├── README.md
│
└── data/
    └── inventory.json
```

## Installation

1. Install Python 3.10 or later.
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Open the terminal.

## Run the Project

```bash
python main.py
```

No external packages are required.

## Example Workflow

1. Select Add Household Item.
2. Enter item name: Laptop.
3. Enter category: Electronics.
4. Enter quantity: 1.
5. Enter price per item: 45000.
6. Enter purchase date.
7. Enter purchase location.
8. Set minimum stock quantity.
9. View All Items.
10. Generate the Inventory Summary.

## Sample Inventory

```text
===========================================
             HOME INVENTORY
===========================================

Item ID          : 1
Item Name        : Laptop
Category         : Electronics
Quantity         : 1
Unit Price       : ₹45000.00
Total Value      : ₹45000.00
Purchase Date    : 2026-12-04
Purchase Location: Electronics Store
Minimum Stock    : 1
Stock Status     : LOW STOCK

-------------------------------------------
```

## Inventory Value Calculation

Total Item Value = Quantity × Unit Price

For example:

Laptop:
1 × ₹45,000 = ₹45,000

## Low Stock Alert

An item is considered low stock when its quantity is less than or equal to its configured minimum stock level.

## Future Improvements

- Add barcode scanning.
- Upload item photographs.
- Export inventory to Excel.
- Generate PDF inventory reports.
- Create a Tkinter graphical interface.
- Add warranty tracking.
- Add purchase and sales history.
- Add inventory charts.

## Data Storage

All inventory records are stored locally in:

`data/inventory.json`

The JSON file is excluded from Git to protect personal inventory information.

## Author

Python Developer
