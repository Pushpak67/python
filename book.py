contact_book = {}

def add_contact():
    name = input("Enter contact name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email address: ")

    contact_book[name] = {"phone": phone, "email": email}
    print(f"\n✓ Contact '{name}' added successfully!\n")
def view_contacts():
    if not contact_book:
        print("\nNo contacts found.\n")
        return

    print("\n")
    for name, details in contact_book.items():
        print(f"Name: {name}")
        print(f"Phone: {details['phone']}")
        print(f"Email: {details['email']}")
        print("---------------------")
    print()

def search_contact():
    name = input("Enter the name to search: ")

    if name in contact_book:
        print("\nContact found:")
        print(f"Name: {name}")
        print(f"Phone: {contact_book[name]['phone']}")
        print(f"Email: {contact_book[name]['email']}\n")
    else:
        print(f"\nContact '{name}' not found.\n")

def remove_contact():
    name = input("Enter the name to remove: ")

    if name in contact_book:
        del contact_book[name]
        print(f"\n✓ Contact '{name}' removed successfully!\n")
    else:
        print(f"\nContact '{name}' does not exist.\n")

def main  ()
    while True:
        print(" The 48 Laws of power")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Remove Contact")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice =="4":
            remove_contact()
        elif choice == "5":
            print("Exiting Contact Book... Goodbye!")
            break
        else:
            print("\nInvalid choice! Please try again.\n")
main()



  


