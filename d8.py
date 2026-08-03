my_dict={
    "key 1": "value 1",
    "key 2": "value 2",
    "key 3": "value 3"
}
contact={
    "name": "zarafshan",
    "phone": "123-456",
    "email": "abc@gmail.com"
}
print (contact["email"])
contact["phone"]="567-987"
print(contact)

contact["address"]="123 street"
print (contact)

del contact["email"]
print (contact)
for key in contact:
    print(key)

# Loop through values only
for value in contact.values():
    print(value)

# Loop through key-value pairs (most useful)
for key, value in contact.items():
    print(f"{key} : {value}")



    # Day 08 - Contact Book App
contacts = {}

def show_menu():
    print("\n===== Contact Book =====")
    print("1. Add contact")
    print("2. View all contacts")
    print("3. Search contact")
    print("4. Update contact")
    print("5. Delete contact")
    print("6. Exit")

def add_contact():
    name = input("Enter name: ").strip()
    phone = input("Enter phone: ").strip()
    email = input("Enter email: ").strip()

    contacts[name] = {
        "phone": phone,
        "email": email
    }
    print(f"Contact '{name}' added successfully.")

def view_contacts():
    if not contacts:
        print("Contact book is empty.")
    else:
        print("\nAll Contacts:")
        for name, info in contacts.items():
            print(f"{name} -> Phone: {info['phone']}, Email: {info['email']}")

def search_contact():
    name = input("Enter name to search: ").strip()
    if name in contacts:
        info = contacts[name]
        print(f"{name} -> Phone: {info['phone']}, Email: {info['email']}")
    else:
        print(f"No contact found with name '{name}'.")

def update_contact():
    name = input("Enter name to update: ").strip()
    if name in contacts:
        phone = input("Enter new phone (leave blank to keep same): ").strip()
        email = input("Enter new email (leave blank to keep same): ").strip()

        if phone:
            contacts[name]["phone"] = phone
        if email:
            contacts[name]["email"] = email

        print(f"Contact '{name}' updated successfully.")
    else:
        print(f"No contact found with name '{name}'.")

def delete_contact():
    name = input("Enter name to delete: ").strip()
    if name in contacts:
        del contacts[name]
        print(f"Contact '{name}' deleted successfully.")
    else:
        print(f"No contact found with name '{name}'.")

def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-6.")

if __name__ == "__main__":
    main()