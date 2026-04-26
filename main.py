from atm.operation import check_balance, deposit, withdraw, show_statement

def atm_menu():
    while True:   # infinite loop (must as per instructions)
        print("\n--- ATM MENU ---")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Statement")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        if choice == 1:
            check_balance()

        elif choice == 2:
            deposit()

        elif choice == 3:
            withdraw()

        elif choice == 4:
            show_statement()

        elif choice == 5:
            print("Thank you for using ATM!")
            break

        else:
            print("Invalid choice! Try again.")


# this ensures file runs properly
if __name__ == "__main__":
    atm_menu()