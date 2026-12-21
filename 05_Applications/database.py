# this file is used to establish a connection to the MySQL database using credentials stored in environment variables. 
import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

load_dotenv()

def create_connection():
    """Create and return a connected MySQL connection.

    Reads database settings from environment variables and returns None
    when the connection cannot be established.
    """

    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

        if connection.is_connected():
            print("Successfully connected to regula_db!")
            return connection

    except (Error, ValueError) as e:
        print(f"Database connection failed: {e}")
        return None
