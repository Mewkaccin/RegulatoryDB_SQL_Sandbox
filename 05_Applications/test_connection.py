
# this is a test file to check the database connection
from database import create_connection
connection = create_connection()

if connection:
    connection.close()
    print("Database connection closed.")
