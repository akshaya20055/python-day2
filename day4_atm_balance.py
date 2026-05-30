balance = 5000

def check_balance():
    print("Current Balance:", balance)

def deposit(amount):
    global balance
    balance += amount
    print("Amount Deposited Successfully")

def withdraw(amount):
    global balance

    if amount <= balance:
        balance -= amount
        print("Withdrawal Successful")

    else:
        print("Insufficient Balance")


print("1. Check Balance")
print("2. Deposit")
print("3. Withdraw")

choice = input("Choose option: ")

if choice == "1":
    check_balance()

elif choice == "2":
    amount = float(input("Enter deposit amount: "))
    deposit(amount)
    check_balance()

elif choice == "3":
    amount = float(input("Enter withdraw amount: "))
    withdraw(amount)
    check_balance()

else:
    print("Invalid Choice")