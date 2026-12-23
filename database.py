import sqlite3

#Connect to database
def connect_db():
    conn = sqlite3.connect("expenses.db")
    return conn

#Create expense table
def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            description TEXT,
            category TEXT,
            amount REAL
        )
    """)

    conn.commit()
    conn.close()

#Run Table creation
create_table()

#Insert expense into database
def add_expense(date, description, category, amount):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO expenses
        (date, description, category, amount)
        VALUES (?, ?, ?, ?)
    """, (date, description, category, amount))
    conn.commit()
    conn.close()

#Fetch all expense
def get_expenses():
    conn=connect_db()
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM expenses")
    records = cursor.fetchall()
    conn.close()
    return records

#Delete expense
def delete_expense(expense_id):
    conn=connect_db()
    cursor=conn.cursor()
    cursor.execute(
        "DELETE FROM expenses WHERE id=?", (expense_id,)
    )
    conn.commit()
    conn.close()