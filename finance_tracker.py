import sqlite3

def connect():
    return sqlite3.connect("finance.db")

def create_table():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            amount REAL NOT NULL,
            date TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def add_transaction(description, amount, date):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO transactions (description, amount, date) VALUES (?, ?, ?)",
                   (description, amount, date))
    conn.commit()
    conn.close()

def show_transactions():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM transactions")
    rows = cursor.fetchall()
    for row in rows:
        print(row)
    conn.close()

def main():
    create_table()
    while True:
        print("\n--- Finance Tracker ---")
        print("1. Add transaction")
        print("2. Show all transactions")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            description = input("Description: ")
            amount = float(input("Amount (negative for expense, positive for income): "))
            date = input("Date (YYYY-MM-DD): ")
            add_transaction(description, amount, date)
            print("Transaction added!")
        elif choice == "2":
            show_transactions()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

main()