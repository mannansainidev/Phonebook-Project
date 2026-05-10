from helper.search import binary_search_contact
import time
import json
# Dictionary for Data in Memory {Name: Number}
Data = {}

# function to Add or Update Data in the Dictionary
def add_data(name, number):
    Data[name] = number
    print(f"Added/Updated: {name} with number {number}")

# function to Remove Data from the Dictionary
def remove_data(name):
    if name in Data:
        removed_number = Data.pop(name)
        print(f"Removed: {name} (Number: {removed_number})")
    else:
        print(f"Contact not found: {name}")

# function to Display All Data in the Dictionary
def display_data():
    if not Data:
        print("Phonebook is currently empty.")
    else:
        print("\nCurrent Contacts in Memory:")
        # Iterating through dictionary items (key, value)
        for name, number in Data.items():
            print(f"- {name}: {number}")

# main Logic for Phonebook Application

try:
    with open("data.json", "r") as f:
        Data = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    Data = {}

if __name__ == "__main__":
    while True:
        print("\n--- Phonebook ---")
        print("1. Add/Update Contact")
        print("2. Remove Contact")
        print("3. Display Contacts")
        print("4. Search")
        print("E. Exit")
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            name = input("Enter contact name: ").strip()
            number = input("Enter phone number: ").strip()
            add_data(name, number)
        elif choice == '2':
            name = input("Enter contact name to remove: ").strip()
            remove_data(name)
        elif choice == '3':
            display_data()
        elif choice == '4':
            print(binary_search_contact(input("Enter Name To search: "),Data))
        elif choice == 'E' or 'e':
            with open("data.json","w") as f:
                json.dump(Data)
            break
        else:
            print(". . . . . . . . . . . . . . . . . . . . . . . . . ..  . . . . .")
            print("Invalid choice. Please try again.!")
            print(". . . . . . . . . . . . . . . . . . . . . . . . . ..  . . . . .")
            time.sleep(2) # for effect
