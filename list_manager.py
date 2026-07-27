number_list = []
while True:
    print("\n--- List Manager Menu ---")
    print("a. Add a number")
    print("b. Remove a number")
    print("c. Display the list")
    print("d. Quit")
    choice = input("choose an option (a-d): ").strip().lower()
    if choice == 'a':
        try:
            num = int(input("Enter an integer to add: "))
            number_list.append(num)
            print(f"Added {num} to the list.")
        except ValueError: 
            print("Error: Invalid input. Please enter a valid integer.")
    elif choice == 'b':
        if not number_list:
            print("The list is currently empty. Nothing to remove.")
            continue
        try:
            index = int(input(f"Enterindex to remove (0 to {len(number_list) - 1}: "))
            removed_val = number_list.pop(index)
            print(f"Removed {removed_val} from index {index}.")
        except ValueError:
            print("Error: please enter a valid integer for the index.")
        except IndexError:
            print("Error: Index out of range. That position does not exist in the list.")
    elif choice == 'c':
         print(f"Current list: {number_list}")
    elif choice == 'd':
        print("Exiting program. Goodbye!.")
        break
    else:
        print("Invalid choice! Please select a, b, c, or d. " )
            
