# Simple Inventory Management System using loops
# loops to display,update,and manage a list of stock items.

# Initialize inventory as a list of dictionaries
inventory = []

#function to display inventory
def display_inventory():
    if not inventory:
        print("\nInventory is empty.\n")
    else:
        print("\nCurrent Inventory:")
        for index, item in enumerate(inventory):
            print(f"{index + 1}. Name: {item['name']} | Quantity: {item['quantity']}")
        print()
        
#function to add a new item
def add_item():
    name = input("Enter item name: ")
    quantity = int(input("Enter quantity: "))
    inventory.append({"name": name, "quantity": quantity})
    print(f"Item '{name}' added successfully!\n")
    
# Function to update item quantity
def update_item():
    display_inventory()
    if inventory:
        try:
            choice = int(input("Enter the item number to update: ")) - 1
            if 0 <= choice < len(inventory):
                new_qty = int(input("Enter new quantity: "))
                inventory[choice]['quantity'] = new_qty
                print("Item updated successfully!\n")
            else:
                print("Invalid item number.\n")
        except ValueError:
            print("Invalid input.\n")
            
            # Function to remove an item
def remove_item():
    display_inventory()
    if inventory:
        try:
            choice = int(input("Enter the item number to remove: ")) - 1
            if 0 <= choice < len(inventory):
                removed = inventory.pop(choice)
                print(f"Item '{removed['name']}' removed successfully!\n")
            else:
                print("Invalid item number.\n")
        except ValueError:
            print("Invalid input.\n")

# Main program loop
while True:
    print("INVENTORY MANAGEMENT SYSTEM")
    print("1. Display Inventory")
    print("2. Add Item")
    print("3. Update Item Quantity")
    print("4. Remove Item")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")
    
    if choice == '1':
        display_inventory()
    elif choice == '2':
        add_item()
    elif choice == '3':
        update_item()
    elif choice == '4':
        remove_item()
    elif choice == '5':
        print("Exiting Inventory System. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.\n")
            

    
