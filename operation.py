from atm.data import balance, transactions

def check_balance():
    print("Current Balance:", balance)


def deposit():
    global balance
    amount = int(input("Enter amount to deposit: "))
    
    if amount > 0:
        balance += amount
        transactions.append(f"Deposited: {amount}")
        print("Deposit successful!")
    else:
        print("Invalid amount!")


def withdraw():
    global balance
    amount = int(input("Enter amount to withdraw: "))
    
    if amount <= balance:
        balance -= amount
        transactions.append(f"Withdrawn: {amount}")
        print("Withdrawal successful!")
    else:
        print("Insufficient balance!")


def show_statement():
    print("\nTransaction History:")
    for t in transactions:
        print(t)