# ========The beginning of the class==========
class Shoe:

    def __init__(self, country, code, product, cost, quantity):
        self.country = country
        self.code = code
        self.product = product
        self.cost = cost
        self.quantity = quantity

    def get_cost(self):
        return self.cost

    def get_quantity(self):
        return self.quantity

    def __str__(self):
        return (
            f"Country: {self.country} | "
            f"Code: {self.code} | "
            f"Product: {self.product} | "
            f"Cost: {self.cost} | "
            f"Quantity: {self.quantity}"
        )


# =============Shoe list===========
shoe_list = []


# ==========Functions outside the class==============
def read_shoes_data():
    shoe_list.clear()
    try:
        with open("inventory.txt", "r") as file:
            next(file, None)  # Skip header line if present
            for line in file:
                cleaned = line.strip()
                if not cleaned:
                    continue
                parts = cleaned.split(",")
                if len(parts) == 5:
                    country, code, product, cost, quantity = [p.strip() for p in parts]
                    shoe_obj = Shoe(country, code, product, int(cost), int(quantity))
                    shoe_list.append(shoe_obj)
    except FileNotFoundError:
        print("Error: 'inventory.txt' was not found.")
    except ValueError:
        print("Error: Invalid number format in 'inventory.txt'.")


def capture_shoes():
    country = input("Enter country: ").strip()
    code = input("Enter code: ").strip()
    product = input("Enter product: ").strip()

    try:
        cost = int(input("Enter cost: ").strip())
        quantity = int(input("Enter quantity: ").strip())
    except ValueError:
        print("Error: Cost and quantity must be whole numbers.")
        return

    new_shoe = Shoe(country, code, product, cost, quantity)
    shoe_list.append(new_shoe)
    print("Shoe added to inventory list.")


def view_all():
    if not shoe_list:
        print("No shoes available.")
        return

    print("All warehouse shoes:")
    for index, shoe in enumerate(shoe_list, start=1):
        print(f"{index}. {shoe}")


def re_stock():
    if not shoe_list:
        print("No shoes available to restock.")
        return

    lowest_shoe = min(shoe_list, key=lambda shoe: shoe.get_quantity())
    print("Shoe with lowest quantity:")
    print(lowest_shoe)

    while True:
        choice = input("Do you want to restock this shoe? (y/n): ").strip().lower()
        if choice in ("y", "yes"):
            try:
                add_qty = int(input("Enter quantity to add: ").strip())
                if add_qty <= 0:
                    print("Please enter a positive whole number.")
                    continue
                lowest_shoe.quantity += add_qty
                print(f"Updated quantity: {lowest_shoe.quantity}")
                break
            except ValueError:
                print("Error: Please enter a valid whole number.")
        elif choice in ("n", "no"):
            print("Restock skipped.")
            break
        else:
            print("Please enter 'y' or 'n'.")


def search_shoe():
    if not shoe_list:
        print("No shoes available to search in the inventory.")
        return None

    target_code = input("Enter shoe code to search: ").strip().lower()
    for shoe in shoe_list:
        if shoe.code.strip().lower() == target_code:
            print(shoe)
            return shoe

    print(f"No shoe found matching code '{target_code}'.")
    return None


def value_per_item():
    if not shoe_list:
        print("No shoes available to calculate value.")
        return

    print("Total value per shoe item:")
    for shoe in shoe_list:
        total_value = shoe.get_cost() * shoe.get_quantity()
        print(f"{shoe.product} ({shoe.code}) -> Total Value: {total_value}")


def highest_qty():
    if not shoe_list:
        print("No shoes available in inventory.")
        return

    top_shoe = max(shoe_list, key=lambda shoe: shoe.get_quantity())
    print("ON SALE - Highest Quantity Shoe:")
    print(top_shoe)


# ==========Main Menu=============
def main():
    read_shoes_data()

    while True:
        print("\n=== Warehouse Shoe Inventory Menu ===")
        print("1. Load / reload inventory from file")
        print("2. Capture new shoe")
        print("3. View all shoes")
        print("4. Restock lowest-quantity shoe")
        print("5. Search shoe by code")
        print("6. View total value per item")
        print("7. Highlight highest-quantity shoe (For Sale)")
        print("8. Exit")

        choice = input("Select an option (1-8): ").strip()

        if choice == "1":
            read_shoes_data()
            print("Inventory loaded.")
        elif choice == "2":
            capture_shoes()
        elif choice == "3":
            view_all()
        elif choice == "4":
            re_stock()
        elif choice == "5":
            search_shoe()
        elif choice == "6":
            value_per_item()
        elif choice == "7":
            highest_qty()
        elif choice == "8":
            print("Exiting inventory system. Goodbye!")
            break
        else:
            print("Invalid option. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()