vending_machine = {
    # Items below are grouped by rows and columns with item code, name, price, and quantity
    "row1": {
        "title": "Canned Hot Drinks",
        "items": {
            "col1": {"code": "1A", "name": "Tea", "price": 1.75, "qty": 10},
            "col2": {"code": "1B", "name": "Coffee", "price": 2.00, "qty": 10},
            "col3": {"code": "1C", "name": "Soup", "price": 2.00, "qty": 10},
            "col4": {"code": "1D", "name": "Hot Chocolate", "price": 2.25, "qty": 10},
            "col5": {"code": "1E", "name": "Matcha Latte", "price": 2.75, "qty": 10},
        }
    },
    "row2": {
        "title": "Bagged Snacks",
        "items": {
            "col1": {"code": "2A", "name": "Potato Chips", "price": 1.75, "qty": 15},
            "col2": {"code": "2B", "name": "Corn Chips", "price": 1.75, "qty": 15},
            "col3": {"code": "2C", "name": "Popcorn", "price": 2.00, "qty": 15},
            "col4": {"code": "2D", "name": "Puff Chips", "price": 2.25, "qty": 15},
            "col5": {"code": "2E", "name": "Onion Rings", "price": 2.50, "qty": 15},
        }
    },
    "row3": {
        "title": "Packaged Bars",
        "items": {
            "col1": {"code": "3A", "name": "Waffle", "price": 1.75, "qty": 8},
            "col2": {"code": "3B", "name": "Chocolate", "price": 2.00, "qty": 8},
            "col3": {"code": "3C", "name": "White Chocolate", "price": 2.00, "qty": 8},
            "col4": {"code": "3D", "name": "Granola", "price": 2.25, "qty": 8},
            "col5": {"code": "3E", "name": "Dark Chocolate", "price": 2.50, "qty": 8},
        }
    },
    "row4": {
        "title": "Canned Cold Drinks",
        "items": {
            "col1": {"code": "4A", "name": "Chilled Water", "price": 1.25, "qty": 10},
            "col2": {"code": "4B", "name": "Iced Tea", "price": 1.75, "qty": 10},
            "col3": {"code": "4C", "name": "Soda", "price": 2.00, "qty": 10},
            "col4": {"code": "4D", "name": "Fruit Juice", "price": 2.50, "qty": 10},
            "col5": {"code": "4E", "name": "Energy Drink", "price": 3.00, "qty": 10},
        }
    },
}

# This function prints items grouped by section with formatted lines
def print_item_list(vending_machine):
    for row in vending_machine.values(): #Goes over each row in the vending machine
        title = row["title"] #Gets the title of the current row
        print(f"\n{title}:") #Prints the title
        for item in row["items"].values(): #Goes over each item in the current row
            print(f"{item['code']}: {item['name']} | Price: {item['price']:.2f} | Stock: {item['qty']}") #Prints that item's details

# This function allows the user to insert money into the vending machine balance
def insert_money(balance):
    while True: #Looped to continuously prompt for money despite errors until the user decides to stop
        insert = input("\nInsert money (e.g., 1.50). Enter 0 to finish: ")
        try:
            amount = float(insert) #Tries to convert the inserted amount to a float
        except ValueError: #If the input is invalid, it will continue to prompt again
            print("Please enter a valid number.")
            continue
        if amount < 0: #Negative amounts will not be accepted and the loop will continue
            print("Cannot insert a negative amount.")
            continue
        if amount == 0: #Entering 0 will break the loop and return the user to menu
            break
        balance += amount #Adds the valid amount to the balance
        print(f"Inserted {amount:.2f}. Current balance: {balance:.2f}")
    return balance #Returns the updated balance to the main function

# This function handles the purchasing of items from the vending machine
def purchase_item(balance, vending_machine):
    while True: #Looped to allow multiple attempts to purchase an item until the user decides to stop
        code = input("\nEnter item code to purchase (e.g., 1A), or 0 to cancel: ").strip().upper() #Strips whitespace and converts input to uppercase
        if code == "0":
            print("Purchase cancelled. Returning to menu")
            return balance #Returns the updated balance to the main function

        found = None #Variable to track if the item is found, starts as None
        for row in vending_machine.values(): #Goes over each row in the vending machine
            for item in row["items"].values(): #Goes over each item in the current row
                if item["code"].upper() == code: #Compares the code inputted with the item's code and converts it to uppercase just in case it is accidentally edited to be lowercase
                    found = item #If a match is found, assigns the item to the found variable
                    break
            if found: #If the item has been found, breaks out of the outer loop as well
                break

        if not found: #If no item was found with the inputted code, informs the user and continues the loop
            print("Invalid code.")
            continue

        if found["qty"] <= 0: #If item found is out of stock, informs the user and continues the loop
            print(f"Sorry, {found['name']} is sold out.")
            continue

        if balance < found["price"]:
            needed = found["price"] - balance #Calculates how much more money is needed for the purchase and assigns it to the needed variable
            print(f"Not enough balance. You need {needed:.2f} more.")
            choice = input("\nInsert more? (y/n): ").strip().lower() #Asks the user if they want to insert more money
            if choice.startswith("y"):
                balance = insert_money(balance) #Calls the insert_money function within this function so the purchase can still be carried out after more money is added
                if balance < found["price"]: #If the balance is still not enough, item purchase is cancelled but loop continues
                    print("Still not enough. Purchase for item cancelled.")
                    continue
            else: #If user does not want to insert more money, item purchase is cancelled but loop continues to prompt for another item
                print("Item purchase cancelled.")
                continue

        balance -= found["price"] #Subtracts the item's price from the balance
        found["qty"] -= 1 #Decreases the item's stock by 1
        print(f"Purchased {found['name']} for {found['price']:.2f}. Remaining balance: {balance:.2f}")
        continue #Continues the loop to allow for more purchases


def main():
    # Balance is defined before the loop and starts at zero but can be added to later
    balance = 0.0
    #Prints the welcome message and menu options the first time this function is ran
    print("\nWelcome to the vending machine!\nEnter 1 to get a list of items\nEnter 2 to insert money\nEnter 3 to purchase an item\nEnter 4 to refund change and/or exit")
    while True: #Main loop to continuously prompt for menu options until the user decides to exit
        try:
            nav = int(input("\nEnter an option number or enter 0 to reprint the menu: "))
        except ValueError: #If the input is invalid, it will prevent the error and continue the loop to prompt again
            print("Please enter a number.")
            continue
        if nav == 0: #0 reprints the menu options without the welcome message in the first run
            print("\nEnter 1 to get a list of items\nEnter 2 to insert money\nEnter 3 to purchase an item\nEnter 4 to refund change and/or exit")
        elif nav == 1:
            print_item_list(vending_machine) #Runs the print_item_list function with the vending_machine dictionary as an argument
        elif nav == 2:
            balance = insert_money(balance) #Runs the insert_money function with the current balance as an argument
        elif nav == 3:
            balance = purchase_item(balance, vending_machine) #Runs the purchase_item function with the current balance and vending_machine dictionary as an argument
        elif nav == 4:
            if balance > 0: #Refund if possible then ask whether to exit
                print(f"Refunding {balance:.2f}")
                balance = 0.0 #Resets balance to zero after refund
            else:
                print("No balance to refund.")

            exit_choice = input("Do you want to exit the machine? (y/n): ").strip().lower()
            if exit_choice.startswith("y"):
                print("Goodbye!")
                break #Exits the main loop and ends the program
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__": #Runs the main function if this file is executed directly
    main()