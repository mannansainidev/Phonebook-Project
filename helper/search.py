# This file contains the search function for the phonebook.
def binary_search_contact(target_name, Data):
    sorted_names = sorted(Data.keys())

    low = 0
    high = len(sorted_names) - 1

    while low <= high:
        mid = (low + high) // 2
        guess = sorted_names[mid]
        
        if guess.lower() == target_name.lower():
            return guess  # Found the actual key
        
        if guess.lower() > target_name.lower():
            high = mid - 1
        else:
            low = mid + 1
    return None