import sqlite3

def init_db():
    """Initializes the database and creates the expenses table if it doesn't exist."""
    try:
        with sqlite3.connect("spendwise.db") as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS expenses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date TEXT NOT NULL,
                    category TEXT NOT NULL,
                    amount REAL NOT NULL,
                    description TEXT,
                    payment_mode TEXT
                )
            """)
            # Ensure the is_subscription column exists for backward compatibility
            add_subscription_column()
            conn.commit()
            print("Database initialized successfully.")
    except sqlite3.Error as e:
        print(f"Database error: {e}")

def add_subscription_column():
    """Adds the is_subscription column to the expenses table if it is missing."""
    try:
        with sqlite3.connect("spendwise.db") as conn:
            cursor = conn.cursor()
            cursor.execute("PRAGMA table_info(expenses)")
            columns = [info[1] for info in cursor.fetchall()]
            if 'is_subscription' not in columns:
                cursor.execute("ALTER TABLE expenses ADD COLUMN is_subscription INTEGER DEFAULT 0")
                conn.commit()
    except sqlite3.Error as e:
        print(f"Error updating table schema: {e}")

def add_expense(date, category, amount, description, payment_mode, is_subscription=0):
    """Inserts a new expense record into the database."""
    try:
        with sqlite3.connect("spendwise.db") as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO expenses (date, category, amount, description, payment_mode, is_subscription)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (date, category, amount, description, payment_mode, is_subscription))
            conn.commit()
            print("Expense added successfully!")
    except sqlite3.Error as e:
        print(f"Error adding expense: {e}")

def get_all_expenses():
    """Retrieves all expense records from the database."""
    try:
        with sqlite3.connect("spendwise.db") as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM expenses")
            return cursor.fetchall()
    except sqlite3.Error as e:
        print(f"Error fetching all expenses: {e}")
        return []

def get_subscriptions():
    """Retrieves only the expenses marked as recurring subscriptions."""
    try:
        with sqlite3.connect("spendwise.db") as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM expenses WHERE is_subscription = 1")
            return cursor.fetchall()
    except sqlite3.Error as e:
        print(f"Error fetching subscriptions: {e}")
        return []

def delete_expense(expense_id):
    """Deletes a specific expense record by its unique ID."""
    try:
        with sqlite3.connect("spendwise.db") as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
            conn.commit()
    except sqlite3.Error as e:
        print(f"Error deleting expense: {e}")

def get_total_spent():
    """Calculates the total sum of all expenses recorded."""
    try:
        with sqlite3.connect("spendwise.db") as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT SUM(amount) FROM expenses")
            result = cursor.fetchone()[0]
            return result if result else 0.0
    except sqlite3.Error as e:
        print(f"Error calculating total: {e}")
        return 0.0