# simple inventory management system using loops

inventory = []

def display_inventory():
    if not inventory:
        print("\nInventory is empty.\n")
    else:
        print("\nCurrent Inventory:")
        for index, item in enumerate(inventory):
            print(f"{index + 1}. Name: {item['name']} | Quantity: {item['quantity']}")
            
 #function to add a new item
def add_item():
     name = input("Enter item name: ")
     quantity = int(input("Enter quantity: "))
     inventory.append({"name": name, "quantity": quantity})
     print(f"Item '{name}' added successfully!\n")
    
#function to update item quantity
def update_item():
    display_inventory()
    if inventory:
        try:
            choice = int(input("Enter the item number to update: "))
            if 0 <= choice < len(inventory):
                new_qty = int(input("Enter new quantity: "))
                inventory[choice]['quantity'] = new_qty
                print("Item updated sucessfully!\n")
            else:
                print("Invalid item number.\n")
        except ValueError:
            print("Invalid input.\n")
            
    #function to remove an item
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
                
    
        
                    
            
            