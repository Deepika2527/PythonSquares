# ATM Simulator v3: Functions Review Project

CORRECT_PIN = 1234
MAX_ATTEMPTS = 3
MIN_NOTE = 100


def login(correct_pin, max_attempts=MAX_ATTEMPTS):
    for attempt in range(1, max_attempts + 1):
        pin = int(input("Enter your 4-digit PIN: "))
        if pin == correct_pin:
            print("Login successful!")
            return True
        attempts_left = max_attempts - attempt
        print("Wrong PIN. Attempts left:", attempts_left)
    print("Card blocked. Too many wrong attempts.")
    return False


def show_menu(bank_name="SBI"):
    print("\n----", bank_name, "ATM ----")
    print("1. Check balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")


def check_balance(balance):
    print("Your balance is Rs.", balance)


def deposit(balance, amount):
    if amount <= 0:
        print("Invalid amount")
        return balance
    print("Deposited Rs.", amount)
    return balance + amount


def withdraw(balance, amount):
    if amount <= 0:
        print("Invalid amount")
        return balance
    if amount > balance:
        print("Insufficient balance")
        return balance
    if amount % MIN_NOTE != 0:
        print("Only multiples of", MIN_NOTE)
        return balance
    print("Please collect Rs.", amount)
    return balance - amount


def run_atm(start_balance=5000):
    balance = start_balance

    if not login(CORRECT_PIN):
        return

    while True:
        show_menu()
        choice = input("Choose an option (1-4): ")

        if choice == "1":
            check_balance(balance)
        elif choice == "2":
            amount = int(input("Enter amount to deposit: "))
            balance = deposit(balance, amount)
        elif choice == "3":
            amount = int(input("Enter amount to withdraw: "))
            balance = withdraw(balance, amount)
        elif choice == "4":
            print("Thank you for banking with us!")
            break
        else:
            print("Invalid choice, try again.")


run_atm()