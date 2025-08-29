"""
Using PostgreSQL with Python

This script demonstrates how to connect to a PostgreSQL database using the psycopg2 package,
perform simple queries, and close the connection.

Note: You need to install the psycopg2-binary package before running this script:
    pip install psycopg2-binary
"""

import psycopg2
from psycopg2 import OperationalError, Error

def connect_to_postgresql(host_name, user_name, user_password, db_name, port=5432):
    """
    Connect to a PostgreSQL database and return the connection object.
    """
    try:
        connection = psycopg2.connect(
            host=host_name,
            user=user_name,
            password=user_password,
            database=db_name,
            port=port
        )
        print(f"Connected to PostgreSQL database '{db_name}' successfully.")
        return connection
    except OperationalError as e:
        print(f"Error while connecting to PostgreSQL: {e}")
        return None

def close_postgresql_connection(connection):
    """
    Close the PostgreSQL database connection.
    """
    if connection:
        connection.close()
        print("PostgreSQL connection closed.")

def create_table(connection):
    """
    Create a sample table in the PostgreSQL database.
    """
    try:
        cursor = connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                age INTEGER,
                email VARCHAR(100) UNIQUE
            );
        """)
        connection.commit()
        cursor.close()
        print("Table 'users' created successfully.")
    except Error as e:
        print(f"Error creating table: {e}")

def insert_sample_data(connection):
    """
    Insert sample data into the users table.
    """
    try:
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO users (name, age, email)
            VALUES (%s, %s, %s)
            ON CONFLICT (email) DO NOTHING;
        """, ("Alice", 30, "alice@example.com"))
        connection.commit()
        cursor.close()
        print("Sample data inserted successfully.")
    except Error as e:
        print(f"Error inserting data: {e}")

def query_users(connection):
    """
    Query and print all users from the users table.
    """
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT id, name, age, email FROM users;")
        rows = cursor.fetchall()
        print("Users in the database:")
        for row in rows:
            print(row)
        cursor.close()
    except Error as e:
        print(f"Error querying users: {e}")

if __name__ == "__main__":
    # Replace these values with your PostgreSQL server credentials
    host = "localhost"
    user = "postgres"
    password = "your_password"
    database = "test_db"
    port = 5432

    conn = connect_to_postgresql(host, user, password, database, port)
    if conn:
        create_table(conn)
        insert_sample_data(conn)
        query_users(conn)
        close_postgresql_connection(conn)
