balance = 5000
def display_menu():
    print("\n===== ATM Menu =====")
    print("1. Credit")
    print("2. Debit")
    print("3. Balance")
    print("4. Exit")
def get_choice():
    return input("Enter your choice (1-4): ")
def credit():
    global balance
    amount = float(input("Enter amount to credit: "))

    if amount <= 0:
        print("Please enter a positive amount.")
    else:
        balance += amount
        print("Amount credited successfully.")
        print("Updated Balance:", balance)
def debit():
    global balance
    amount = float(input("Enter amount to debit: "))

    if amount <= 0:
        print("Please enter a positive amount.")
    elif amount > balance:
        print("Insufficient balance.")
    else:
        balance -= amount
        print("Amount debited successfully.")
        print("Updated Balance:", balance)
def check_balance():
    print("Current Balance:", balance)
def main():
    while True:
        display_menu()
        choice = get_choice()

        if choice == "1":
            credit()
        elif choice == "2":
            debit()
        elif choice == "3":
            check_balance()
        elif choice == "4":
            print("Thank you for using ATM. Goodbye!")
            break
        else:
            print("Invalid choice. Please select between 1-4.")
main()
