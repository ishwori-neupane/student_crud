
import sqlite3
from tkinter.tix import ROW

# Connect to database
conn = sqlite3.connect("example.db")

# Create cursor
cursor = conn.cursor()




cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY,
        user_id INTEGER NOT NULL REFERENCES users(id),
        total_ents INTEGER NOT NULL
    )
""")
# Create users table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL
    )
""")

# cursor.execute("ALTER TABLE users ADD COLUMN email TEXT NOT NULL")

users=[("Alice","alice@example.com"),("Bob","bob@example.com")]

sql="SELECT * FROM users WHERE name='Alice'"

# for row in cursor.fetchall()
# Insert users into the table


# sqldelete="DELETE FROM users WHERE name='Alice'"
# cursor.execute(sqldelete)

sqlupdate="UPDATE users SET email='alice.updated@example.com' WHERE name='Alice'"
cursor.execute(sqlupdate)

cursor.execute("SELECT   * FROM users LIMIT 5 OFFSET 9")
for row in cursor.fetchall():
    print(row)

# for user in users:
cursor.executemany("INSERT INTO users (name, email) VALUES (?, ?)", users)

# Save changes
conn.commit()

# Close connection
conn.close()

print("Database and users table created successfully!")
