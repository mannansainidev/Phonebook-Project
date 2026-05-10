# This file contains the search function for the phonebook
def binary_search_contact(target_name, Data):
    sorted_names = sorted(Data.keys())
    # Binary Search Algorithm
    low = 0
    high = len(sorted_names) - 1

    while low <= high:
        mid = (low + high) // 2
        guess = sorted_names[mid]
        
        if guess.lower() == target_name.lower():
            phone_number = Data[guess]
            return f"{guess}: {phone_number}"
        
        if guess.lower() > target_name.lower():
            high = mid - 1
        else:
            low = mid + 1
    return None # Not found
