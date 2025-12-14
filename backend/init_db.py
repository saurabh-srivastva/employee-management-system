from database import get_db_connection

conn = get_db_connection()
cursor = conn.cursor()

# Employee table
cursor.execute("DROP TABLE IF EXISTS employees")

cursor.execute("""
CREATE TABLE employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id TEXT UNIQUE NOT NULL,
    name TEXT NOT NULL,
    role TEXT NOT NULL
)
""")



# Attendance table
cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_name TEXT NOT NULL,
    date TEXT NOT NULL,
    present INTEGER NOT NULL
)
""")

# Salary table
cursor.execute("""
CREATE TABLE IF NOT EXISTS salary (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_name TEXT NOT NULL,
    basic REAL NOT NULL,
    working_days INTEGER NOT NULL,
    present_days INTEGER NOT NULL,
    final_salary REAL NOT NULL
)
""")

conn.commit()
conn.close()

print("Database initialized successfully")
