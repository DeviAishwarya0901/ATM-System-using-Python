import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="viji_1978",  
    database="atmm"
)

cursor = db.cursor()

def create_account():
    acounts = int(input("Enter account number: "))
    name = input("Enter name: ")
    balance = float(input("Enter initial balance: "))

    cursor.execute(
        "SELECT acounts FROM accounts WHERE acounts=%s",
        (acounts,)
    )

    if cursor.fetchone():
        print(" Account already exists!")
        return

    cursor.execute(
        "INSERT INTO acounts VALUES (%s, %s, %s)",
        (acounts, name, balance)
    )
    db.commit()
    print("Account created successfully!")

def check_balance():
    acounts = int(input("Enter account number: "))

    cursor.execute(
        "SELECT balance FROM acounts WHERE acounts=%s",
        (acounts)
    )
    result = cursor.fetchone()

    if result is None:
        print(" Account not found!")
    else:
        print(" Balance:", result[0])

def withdraw_money():
    acounts = int(input("Enter account number: "))
    amount = float(input("Enter withdrawal amount: "))

    if amount <= 0:
        print(" Invalid amount")
        return

    cursor.execute(
        "SELECT balance FROM acounts WHERE acounts=%s",
        (acounts,)
    )
    result = cursor.fetchone()

    if result is None:
        print(" Account not found!")
        return

    balance = float(result[0])

    if amount > balance:
        print(" Insufficient balance!")
        return

    new_balance = balance - amount

    cursor.execute(
        "UPDATE acounts SET balance=%s WHERE acounts=%s",
        (new_balance, acounts,)
    )
    db.commit()

    print("Withdrawal successful")
    print("Remaining balance:", new_balance)


while True:
    print("\n--- ATM MENU ---")
    print("1. Create Account")
    print("2. Check Balance")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        create_account()
    elif choice == "2":
        check_balance()
    elif choice == "3":
        withdraw_money()
    elif choice == "4":
        print("Thank you for using ATM ")
        break
    else:
        print("Invalid choice!")
cursor.close()
db.close()