import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "sales.db")


def init_db() -> None:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer TEXT NOT NULL,
            region TEXT NOT NULL,
            product TEXT NOT NULL,
            category TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            order_date TEXT NOT NULL
        )
        """
    )
    cur.execute("DELETE FROM sales")
    sample_rows = [
        ("Aarav Sharma", "North", "Laptop Pro", "Electronics", 2, 1200.00, "2026-01-12"),
        ("Priya Nair", "South", "Wireless Mouse", "Accessories", 5, 25.00, "2026-01-18"),
        ("Rohan Verma", "West", "Standing Desk", "Furniture", 1, 450.00, "2026-02-02"),
        ("Sneha Reddy", "South", "Laptop Pro", "Electronics", 1, 1200.00, "2026-02-14"),
        ("Kiran Patel", "West", "Mechanical Keyboard", "Accessories", 3, 95.00, "2026-02-20"),
        ("Ananya Gupta", "North", "Monitor 27-inch", "Electronics", 2, 320.00, "2026-03-05"),
        ("Vikram Singh", "East", "Ergonomic Chair", "Furniture", 2, 280.00, "2026-03-11"),
        ("Meera Iyer", "South", "USB-C Hub", "Accessories", 4, 45.00, "2026-03-19"),
        ("Arjun Das", "East", "Monitor 27-inch", "Electronics", 1, 320.00, "2026-04-03"),
        ("Divya Rao", "North", "Ergonomic Chair", "Furniture", 1, 280.00, "2026-04-08"),
    ]
    cur.executemany(
        """
        INSERT INTO sales (customer, region, product, category, quantity, unit_price, order_date)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        sample_rows,
    )
    conn.commit()
    conn.close()
    print(f"Database initialized at {DB_PATH} with {len(sample_rows)} rows.")


if __name__ == "__main__":
    init_db()
