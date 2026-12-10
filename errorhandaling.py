
my_file = "file.txt"


def add_contacts(file):
    try:
        name = input("Enter your name: ").strip()
        phone = input("Enter your phone number: ").strip()

        if not name or not phone:
            print("Name and phone cannot be empty!")
            return

        with open(file, "a", encoding="utf-8") as f:
            f.write(f"{name},{phone}\n")

        print("Contact added successfully!")

    except PermissionError:
        print("You do not have permission to access this file.")

    except OSError as e:
        print("File error:", e)


def show_contacts(file):
    try:
        with open(file, "r", encoding="utf-8") as f:
            data = f.read()

            if data:
                print(data)
            else:
                print("No contacts found.")

    except FileNotFoundError:
        print("Contacts file does not exist.")

    except PermissionError:
        print("You cannot access this file.")


def search_contacts(file, search_name):
    try:
        with open(file, "r", encoding="utf-8") as f:
            found = False

            for line in f:
                name, phone = line.strip().split(",", 1)

                if name.lower() == search_name.lower():
                    print("Name:", name)
                    print("Phone:", phone)
                    found = True

            if not found:
                print("Contact not found.")

    except FileNotFoundError:
        print("Contacts file does not exist.")

    except PermissionError:
        print("You cannot access this file.")


def read_contacts():
    try:
        with open(my_file, "r", encoding="utf-8") as f:
            return f.read()

    except FileNotFoundError:
        print("File not found!")
        return ""

    except OSError as e:
        print("Error:", e)
        return ""


while True:

    print("\n1. Add contacts")
    print("2. Show contacts")
    print("3. Search contacts")
    print("4. Read contacts")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contacts(my_file)

    elif choice == "2":
        show_contacts(my_file)

    elif choice == "3":
        name = input("Enter name to search: ")
        search_contacts(my_file, name)

    elif choice == "4":
        print(read_contacts())

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
        