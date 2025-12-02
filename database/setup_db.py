import sqlite3

def init_db():
    conn = sqlite3.connect("restaurants.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS restaurants (
            id INTEGER PRIMARY KEY,
            name TEXT,
            lat REAL,
            lon REAL,
            rating REAL
        )
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
