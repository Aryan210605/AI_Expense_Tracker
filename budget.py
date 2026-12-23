
import sqlite3

def create_budget_table():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS budgets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            month TEXT UNIQUE,
            budget REAL
        )
    """)

    conn.commit()
    conn.close()


def set_budget(month, amount):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO budgets (month, budget)
        VALUES (?, ?)
        ON CONFLICT(month)
        DO UPDATE SET budget = excluded.budget
    """, (month, amount))

    conn.commit()
    conn.close()


def get_budget(month):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT budget FROM budgets WHERE month = ?",
        (month,)
    )

    result = cursor.fetchone()
    conn.close()

    return result[0] if result else 0
