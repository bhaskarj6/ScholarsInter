import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()
cursor.execute("""
               CREATE TABLE IF NOT EXISTS auth_users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL,              -- e.g. 'admin' or 'staff'
    mfa_secret TEXT NOT NULL         -- secret key for MFA
);
                """)
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone TEXT NOT NULL,
    email TEXT NOT NULL,
    course TEXT,
    seat INTEGER UNIQUE,
    start_date TEXT,
    active_status INTEGER DEFAULT 1,
    payment_plan TEXT,             
    renewal_date TEXT,
    payment_mode TEXT,
    remarks TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS seats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    total_seats INTEGER NOT NULL
)
""")

# Initialize total seats = 110
cursor.execute("DELETE FROM seats")
cursor.execute("INSERT INTO seats (total_seats) VALUES (110)")

conn.commit()
conn.close()
