def load_names():
    """
    Load names from text file
    Person 3: Main menu and file handling
    """
    try:
        with open('names.txt', 'r') as file:
            names = [line.strip() for line in file.readlines()]
        return names
    except FileNotFoundError:
        return []

def save_names(names):
    """
    Save names to text file
    Person 3: Main menu and file handling
    """
    with open('names.txt', 'w') as file:
        for name in names:
            file.write(name + '\n')

def add_name(names):
    """
    Person 1: Add name function
    """
    name = input("Enter name to add: ").strip()
    if name:
        names.append(name)
        save_names(names)
        print(f"'{name}' added successfully!")
    else:
        print("Name cannot be empty!")
    return names

def remove_name(names):
    """
    Person 2: Remove name function
    """
    if not names:
        print("No names in the list!")
        return names
    
    print("\nCurrent names:")
    for i, name in enumerate(names, 1):
        print(f"{i}. {name}")
    
    try:
        choice = int(input("\nEnter number to remove: "))
        if 1 <= choice <= len(names):
            removed_name = names.pop(choice - 1)
            save_names(names)
            print(f"'{removed_name}' removed successfully!")
        else:
            print("Invalid number!")
    except ValueError:
        print("Please enter a valid number!")
    
    return names

def show_names(names):
    """
    Person 3: Show all names
    """
    if not names:
        print("No names in the list!")
    else:
        print("\nAll names:")
        for i, name in enumerate(names, 1):
            print(f"{i}. {name}")

def main_menu():
    """
    Person 3: Main menu function
    """
    names = load_names()
    
    while True:
        print("\n=== Name List Manager ===")
        print("1. Add name")
        print("2. Remove name")
        print("3. Show all names")
        print("4. Exit")
        
        choice = input("Choose an option (1-4): ").strip()
        
        if choice == '1':
            names = add_name(names)
        elif choice == '2':
            names = remove_name(names)
        elif choice == '3':
            show_names(names)
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1-4.")

if __name__ == "__main__":
    main_menu()