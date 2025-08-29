"""
Connecting to Databases in Python - SQLite Example

This script demonstrates how to connect to an SQLite database using Python's built-in sqlite3 module.
It covers creating a connection, creating a cursor, and closing the connection.

SQLite is a lightweight, file-based relational database that requires no separate server process.
"""

import sqlite3

def connect_to_db(db_name="example.db"):
    """
    Connect to an SQLite database (or create it if it doesn't exist).
    Returns the connection object.
    """
    try:
        conn = sqlite3.connect(db_name)
        print(f"Connected to database '{db_name}' successfully.")
        return conn
    except sqlite3.Error as e:
        print(f"Error connecting to database: {e}")
        return None

def close_connection(conn):
    """
    Close the database connection.
    """
    if conn:
        conn.close()
        print("Database connection closed.")

if __name__ == "__main__":
    connection = connect_to_db()
    # Perform database operations here
    close_connection(connection)
