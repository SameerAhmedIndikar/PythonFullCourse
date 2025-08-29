"""
Using MySQL with Python

This script demonstrates how to connect to a MySQL database using the mysql-connector-python package,
perform simple queries, and close the connection.

Note: You need to install the mysql-connector-python package before running this script:
    pip install mysql-connector-python
"""

import mysql.connector
from mysql.connector import Error

def connect_to_mysql(host_name, user_name, user_password, db_name):
    """
    Connect to a MySQL database and return the connection object.
    """
    try:
        connection = mysql.connector.connect(
            host=host_name,
            user=user_name,
            password=user_password,
            database=db_name
        )
        if connection.is_connected():
            print(f"Connected to MySQL database '{db_name}' successfully.")
            return connection
    except Error as e:
        print(f"Error while connecting to MySQL: {e}")
        return None

def close_mysql_connection(connection):
    """
    Close the MySQL database connection.
    """
    if connection and connection.is_connected():
        connection.close()
        print("MySQL connection closed.")

if __name__ == "__main__":
    # Replace these values with your MySQL server credentials
    host = "localhost"
    user = "root"
    password = "your_password"
    database = "test_db"

    conn = connect_to_mysql(host, user, password, database)
    # Perform database operations here
    close_mysql_connection(conn)
