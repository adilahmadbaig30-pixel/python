balance = 50000
pin = 1234
attempts = 0
logged_in = False


def show_menu():
    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")


# Step 1: PIN check (maximum 3 tries)
while attempts < 3:
    entered_pin = int(input("Enter your PIN: "))
    if entered_pin == pin:
        logged_in = True
        break
    attempts += 1
    print("Wrong PIN")

# Step 2: Menu
if not logged_in:
    print("Card blocked")
else:
    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            print("Your balance is:", balance)
            
        elif choice == "2":
            amount = int(input("Enter amount to deposit: "))
            if amount > 0:
                balance = balance + amount
                print("Deposit successful")
            else:
                print("Invalid amount")

        elif choice == "3":
            amount = int(input("Enter amount to withdraw: "))
            if 0 < amount <= balance:
                balance = balance - amount
                print("Please take your cash")
            else:
                print("Insufficient balance")

        elif choice == "4":
            print("Thank you")
            break

        else:
            print("Invalid choice")