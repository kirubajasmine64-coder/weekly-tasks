#  balance
balance = 10000
#  deposit money
def deposit():
    global balance
    amount = float(input("Enter amount to deposit: "))
    
    if amount > 0:
        balance += amount
        print("Deposit successful.")
    else:
        print("Invalid deposit amount.")


#  withdraw money
def withdraw():
    global balance
    amount = float(input("Enter amount to withdraw: "))
    
    if amount > balance:
        print("Insufficient balance.")
    elif amount <= 0:
        print("Invalid withdrawal amount.")
    else:
        balance -= amount
        print("Withdrawal successful.")


#  check balance
def check_balance():
    print("Current Balance:", balance)


# Main function (menu-driven)
def main():
    while True:
        print("\n--- Banking Menu ---")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Exit")
        
        choice = int(input("Enter your choice: "))
        
        if choice == 1:
            deposit()
        elif choice == 2:
            withdraw()
        elif choice == 3:
            check_balance()
        elif choice == 4:
            print("Thank you for using the banking application.")
            break
        else:
            print("Invalid choice. Try again.")


# Program execution starts here
main()
