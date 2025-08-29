"""
CRUD Operations in SQLite with Python

This script demonstrates how to perform basic CRUD (Create, Read, Update, Delete) operations
using Python's sqlite3 module.
"""

import sqlite3

def create_table(conn):
    """
    Create a sample table named 'users'.
    """
    try:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER,
                email TEXT UNIQUE
            )
        ''')
        conn.commit()
        print("Table 'users' created successfully.")
    except sqlite3.Error as e:
        print(f"Error creating table: {e}")

def insert_user(conn, name, age, email):
    """
    Insert a new user into the 'users' table.
    """
    try:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO users (name, age, email) VALUES (?, ?, ?)
        ''', (name, age, email))
        conn.commit()
        print(f"User '{name}' inserted successfully.")
    except sqlite3.Error as e:
        print(f"Error inserting user: {e}")

def fetch_users(conn):
    """
    Fetch all users from the 'users' table.
    """
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users')
        rows = cursor.fetchall()
        print("Users:")
        for row in rows:
            print(row)
    except sqlite3.Error as e:
        print(f"Error fetching users: {e}")

def update_user_email(conn, user_id, new_email):
    """
    Update the email of a user by user_id.
    """
    try:
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE users SET email = ? WHERE id = ?
        ''', (new_email, user_id))
        conn.commit()
        print(f"User ID {user_id} email updated to '{new_email}'.")
    except sqlite3.Error as e:
        print(f"Error updating user email: {e}")

def delete_user(conn, user_id):
    """
    Delete a user by user_id.
    """
    try:
        cursor = conn.cursor()
        cursor.execute('DELETE FROM users WHERE id = ?', (user_id,))
        conn.commit()
        print(f"User ID {user_id} deleted successfully.")
    except sqlite3.Error as e:
        print(f"Error deleting user: {e}")

if __name__ == "__main__":
    conn = sqlite3.connect("example.db")
    create_table(conn)
    insert_user(conn, "Alice", 30, "alice@example.com")
    insert_user(conn, "Bob", 25, "bob@example.com")
    fetch_users(conn)
    update_user_email(conn, 1, "alice_new@example.com")
    fetch_users(conn)
    delete_user(conn, 2)
    fetch_users(conn)
    conn.close()
