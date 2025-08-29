"""
Using SQLAlchemy ORM with Python

This script demonstrates how to use SQLAlchemy ORM to interact with a database.
It covers defining models, creating tables, and performing basic CRUD operations.

Note: You need to install SQLAlchemy before running this script:
    pip install sqlalchemy
"""
  
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    age = Column(Integer)
    email = Column(String(100), unique=True)

    def __repr__(self):
        return f"<User(name={self.name}, age={self.age}, email={self.email})>"

def main():
    # Create an SQLite database in memory
    engine = create_engine('sqlite:///sqlalchemy_example.db', echo=True)

    # Create all tables
    Base.metadata.create_all(engine)

    # Create a session
    Session = sessionmaker(bind=engine)
    session = Session()

    # Create new users
    # To avoid UNIQUE constraint error, check if users already exist before adding
    existing_users = session.query(User).filter(User.email.in_(["alice@example.com", "bob@example.com"])).all()
    existing_emails = {user.email for user in existing_users}

    if "alice@example.com" not in existing_emails:
        user1 = User(name="Alice", age=30, email="alice@example.com")
        session.add(user1)

    if "bob@example.com" not in existing_emails:
        user2 = User(name="Bob", age=25, email="bob@example.com")
        session.add(user2)

    # Commit the session
    session.commit()

    # Query users
    users = session.query(User).all()
    print("Users in the database:")
    for user in users:
        print(user)

    # Update a user
    user_to_update = session.query(User).filter_by(name="Alice").first()
    if user_to_update:
        user_to_update.email = "alice_new@example.com"
        session.commit()

    # Delete a user
    user_to_delete = session.query(User).filter_by(name="Bob").first()
    if user_to_delete:
        session.delete(user_to_delete)
        session.commit()

    # Final users list
    users = session.query(User).all()
    print("Users after update and delete:")
    for user in users:
        print(user)

if __name__ == "__main__":
    main()
