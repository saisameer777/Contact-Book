contacts = {}

while True:
    print("\n1. Add Contact")
    print("2. View Contacts")
    print("3. Delete Contact")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Name: ")
        phone = input("Phone: ")
        contacts[name] = phone
        print("Contact Added!")

    elif choice == "2":
        for name, phone in contacts.items():
            print(f"{name}: {phone}")

    elif choice == "3":
        name = input("Enter Name: ")
        contacts.pop(name, None)
        print("Contact Deleted!")

    elif choice == "4":
        break
