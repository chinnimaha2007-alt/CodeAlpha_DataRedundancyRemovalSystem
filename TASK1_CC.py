# Import SQLite library
import sqlite3
# Create or connect to database
conn = sqlite3.connect("cloud_database.db")
# Create cursor object to execute SQL queries
cursor = conn.cursor()
# Create users table if it does not exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE
)
""")
# Save changes
conn.commit()
# Function to validate and add user
def add_user(name, email):

    # Check if email already exists in database
    cursor.execute(
        "SELECT * FROM users WHERE email=?",
        (email,)
    )
    result = cursor.fetchone()
    # If record exists, classify as redundant
    if result:
        print("\nDuplicate Data Detected")
        print("Classification: REDUNDANT")
    # Otherwise insert unique record
    else:
        cursor.execute(
            "INSERT INTO users(name,email) VALUES (?,?)",
            (name, email)
        )
        conn.commit()
        print("\nData Added Successfully")
        print("Classification: VERIFIED")
# Main program starts here
print("===== Data Redundancy Removal System =====")
while True:
    # Get user input
    name = input("\nEnter Name: ")
    email = input("Enter Email: ")
    # Validate and store data
    add_user(name, email)
    # Ask user whether to continue
    choice = input("\nAdd More Records? (yes/no): ")
    if choice.lower() != "yes":
        break
# Close database connection
conn.close()
print("\nDatabase Connection Closed")
print("Program Ended Successfully")