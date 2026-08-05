from datetime import datetime

# -----------------------------
# Customers
# -----------------------------
customers = [
    {"name": "Avi Cohen", "pin": "1234", "balance": 1000},
    {"name": "Yossi Cohen", "pin": "6543", "balance": 500},
    {"name": "Yuri Levi", "pin": "5852", "balance": 800}
]


# -----------------------------
# Functions
# -----------------------------
def find_customer(name):
    for customer in customers:
        if customer["name"].lower() == name.lower():
            return customer
    return None


def valid_deposit(amount):
    """Returns True if amount can be made from 20,50,100 bills"""

    if amount <= 0:
        return False

    for hundreds in range(amount // 100 + 1):
        for fifties in range((amount - hundreds * 100) // 50 + 1):
            remaining = amount - (hundreds * 100) - (fifties * 50)
            if remaining % 20 == 0:
                return True

    return False


def deposit(customer):
    try:
        amount = int(input("How much would you like to deposit? "))

        if valid_deposit(amount):
            customer["balance"] += amount
            print("Deposit completed successfully.")
        else:
            print("Invalid amount.")
            print("Amount must be possible using 20, 50 and 100 bills.")

    except ValueError:
        print("Please enter numbers only.")


def withdraw(customer):

    print("\nWithdraw Menu")
    print("1 - 50")
    print("2 - 100")
    print("3 - 150")
    print("4 - 300")
    print("5 - Other")

    option = input("Choose option: ")

    if option == "1":
        amount = 50

    elif option == "2":
        amount = 100

    elif option == "3":
        amount = 150

    elif option == "4":
        amount = 300

    elif option == "5":
        try:
            amount = int(input("Enter amount: "))
        except ValueError:
            print("Invalid amount.")
            return

    else:
        print("Invalid input.")
        return

    if amount <= 0:
        print("Amount must be positive.")
        return

    if customer["balance"] >= amount:
        customer["balance"] -= amount
        print("Withdrawal completed successfully.")
    else:
        print("Sorry, you don't have enough balance.")


def check_balance(customer):
    print(f"\nYour current balance is {customer['balance']} NIS")


def change_pin(customer):

    current = input("Enter current PIN: ")

    if current != customer["pin"]:
        print("Incorrect PIN.")
        return

    new_pin = input("Enter new 4-digit PIN: ")

    if len(new_pin) != 4 or not new_pin.isdigit():
        print("PIN must contain exactly 4 digits.")
        return

    customer["pin"] = new_pin

    print("PIN changed successfully.")


def receipt(customer):

    print("\n------------------------------")
    print(f"Hello {customer['name']}")
    print("Date:", datetime.now().strftime("%d/%m/%Y %H:%M:%S"))
    print(f"Current Balance: {customer['balance']} NIS")
    print("Thank you for using your ATM")
    print("------------------------------")


def atm_menu(customer):

    while True:

        print("\n========== ATM MENU ==========")
        print("d - Deposit Money")
        print("w - Withdraw Money")
        print("c - Check Balance")
        print("p - Change PIN")
        print("r - Print Receipt")
        print("q - Quit")

        choice = input("Choose option: ").strip().lower()

        if choice == "d":
            deposit(customer)

        elif choice == "w":
            withdraw(customer)

        elif choice == "c":
            check_balance(customer)

        elif choice == "p":
            change_pin(customer)

        elif choice == "r":
            receipt(customer)

        elif choice == "q":
            print(f"\nGOODBYE {customer['name'].upper()}, HAVE A NICE DAY")
            break

        else:
            print("Invalid input.")


# -----------------------------
# Main Program
# -----------------------------

print("========== ATM ==========")

name = input("Enter your full name: ")

customer = find_customer(name)

if customer is None:
    print("Customer not found.")

else:

    print(f"\nWelcome {customer['name']}")

    attempts = 3

    while attempts > 0:

        pin = input("Enter your 4-digit PIN: ")

        if pin == customer["pin"]:

            print("Login successful.")
            atm_menu(customer)
            break

        else:
            attempts -= 1

            if attempts > 0:
                print("Wrong PIN.")
                print(f"Attempts left: {attempts}")

            else:
                print("Your account has been locked.")
