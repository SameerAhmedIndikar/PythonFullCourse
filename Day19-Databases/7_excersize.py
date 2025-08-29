"""
Exercise Questions and Answers on Python Database Operations

This file contains 10 questions with code answers based on Python database operations
covered in the tutorial files.
"""

# 1. What is a database?
question_1 = """
Q1: What is a database?
A database is an organized collection of data that can be easily accessed, managed, and updated.
"""

# 2. How to connect to SQLite using Python?
question_2 = """
Q2: How to connect to an SQLite database using Python?
Answer:
import sqlite3

def connect_to_db(db_name="example.db"):
    try:
        conn = sqlite3.connect(db_name)
        print(f"Connected to database '{db_name}' successfully.")
        return conn
    except sqlite3.Error as e:
        print(f"Error connecting to database: {e}")
        return None
"""

# 3. How to create a table in SQLite?
question_3 = """
Q3: How to create a table in SQLite using Python?
Answer:
def create_table(conn):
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
"""

# 4. How to insert data into SQLite?
question_4 = """
Q4: How to insert data into an SQLite table using Python?
Answer:
def insert_user(conn, name, age, email):
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO users (name, age, email) VALUES (?, ?, ?)
    ''', (name, age, email))
    conn.commit()
    print(f"User '{name}' inserted successfully.")
"""

# 5. How to update data in SQLite?
question_5 = """
Q5: How to update data in an SQLite table using Python?
Answer:
def update_user_email(conn, user_id, new_email):
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE users SET email = ? WHERE id = ?
    ''', (new_email, user_id))
    conn.commit()
    print(f"User ID {user_id} email updated to '{new_email}'.")
"""

# 6. How to delete data in SQLite?
question_6 = """
Q6: How to delete data from an SQLite table using Python?
Answer:
def delete_user(conn, user_id):
    cursor = conn.cursor()
    cursor.execute('DELETE FROM users WHERE id = ?', (user_id,))
    conn.commit()
    print(f"User ID {user_id} deleted successfully.")
"""

# 7. How to connect to MySQL using Python?
question_7 = """
Q7: How to connect to a MySQL database using Python?
Answer:
import mysql.connector
from mysql.connector import Error

def connect_to_mysql(host_name, user_name, user_password, db_name):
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
"""

# 8. How to use SQLAlchemy ORM to define models and perform CRUD?
question_8 = """
Q8: How to use SQLAlchemy ORM to define models and perform CRUD operations?
Answer:
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    age = Column(Integer)
    email = Column(String(100), unique=True)

engine = create_engine('sqlite:///sqlalchemy_example.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()

# Create
new_user = User(name="Alice", age=30, email="alice@example.com")
session.add(new_user)
session.commit()

# Read
users = session.query(User).all()
for user in users:
    print(user)

# Update
user_to_update = session.query(User).filter_by(name="Alice").first()
if user_to_update:
    user_to_update.email = "alice_new@example.com"
    session.commit()

# Delete
user_to_delete = session.query(User).filter_by(name="Alice").first()
if user_to_delete:
    session.delete(user_to_delete)
    session.commit()
"""

# 9. How to connect to PostgreSQL using psycopg2?
question_9 = """
Q9: How to connect to a PostgreSQL database using Python's psycopg2?
Answer:
import psycopg2
from psycopg2 import OperationalError

def connect_to_postgresql(host_name, user_name, user_password, db_name, port=5432):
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
"""

# 10. How to create a table and insert data in PostgreSQL?
question_10 = """
Q10: How to create a table and insert data in PostgreSQL using psycopg2?
Answer:
def create_table(connection):
    cursor = connection.cursor()
    cursor.execute(\"\"\"
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            age INTEGER,
            email VARCHAR(100) UNIQUE
        );
    \"\"\")
    connection.commit()
    cursor.close()
    print("Table 'users' created successfully.")

def insert_sample_data(connection):
    cursor = connection.cursor()
    cursor.execute(\"\"\"
        INSERT INTO users (name, age, email)
        VALUES (%s, %s, %s)
        ON CONFLICT (email) DO NOTHING;
    \"\"\", ("Alice", 30, "alice@example.com"))
    connection.commit()
    cursor.close()
    print("Sample data inserted successfully.")
"""

def print_all_questions():
    for i in range(1, 11):
        print(globals()[f"question_{i}"])
        print("\n" + "-"*80 + "\n")

if __name__ == "__main__":
    print_all_questions()
