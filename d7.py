
fruits = ["apple", "banana", "cherry"]

print(fruits[0])      # apple (first item)
print(fruits[-1])     # cherry (last item)
print(fruits[1:3])    # ['banana', 'cherry'] (slicing)

fruits.append("mango")          # adds to the end
fruits.insert(1, "orange")      # adds "orange" at index 1
fruits.extend(["grape", "kiwi"]) # adds multiple items at once

fruits.remove("banana")   # removes by value
fruits.pop()               # removes and returns last item
fruits.pop(0)               # removes item at index 0
del fruits[1]                # deletes item at index 1
fruits.clear()               # empties the entire list


for fruit in fruits:
    print(fruit)

# with index
for index, fruit in enumerate(fruits):
    print(index, fruit)

# while loop
i = 0
while i < len(fruits):
    print(fruits[i])
    i += 1


# Day 07 - Shopping List App
# A simple console app to add, view, and manage items on a shopping list.

shopping_list = []

def show_menu():
    print("\n===== Shopping List App =====")
    print("1. Add item")
    print("2. View list")
    print("3. Remove item")
    print("4. Clear list")
    print("5. Exit")

def add_item():
    item = input("Enter item to add: ").strip()
    if item:
        shopping_list.append(item)
        print(f"'{item}' added to your shopping list.")
    else:
        print("Item cannot be empty.")

def view_list():
    if not shopping_list:
        print("Your shopping list is empty.")
    else:
        print("\nYour Shopping List:")
        for index, item in enumerate(shopping_list, start=1):
            print(f"{index}. {item}")

def remove_item():
    view_list()
    if shopping_list:
        try:
            choice = int(input("Enter item number to remove: "))
            if 1 <= choice <= len(shopping_list):
                removed = shopping_list.pop(choice - 1)
                print(f"'{removed}' removed from your list.")
            else:
                print("Invalid item number.")
        except ValueError:
            print("Please enter a valid number.")

def clear_list():
    shopping_list.clear()
    print("Shopping list cleared.")

def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_item()
        elif choice == "2":
            view_list()
        elif choice == "3":
            remove_item()
        elif choice == "4":
            clear_list()
        elif choice == "5":
            print("Goodbye! Happy shopping!")
            break
        else:
            print("Invalid choice. Please select 1-5.")

if __name__ == "__main__":
    main()