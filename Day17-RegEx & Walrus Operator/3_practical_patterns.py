# 3_practical_patterns.py
# Practical regex patterns: email, phone, URL, password validation

import re

def validate_email(email):
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return re.match(pattern, email) is not None

def validate_phone(phone):
    # Matches phone numbers like: 123-456-7890, (123) 456-7890, 1234567890, 123.456.7890
    pattern = r"^(?:\(\d{3}\)|\d{3}[-.]?)\d{3}[-.]?\d{4}$"
    return re.match(pattern, phone) is not None

def validate_url(url):
    pattern = (r"^(https?://)?"  # optional http or https scheme
               r"([a-zA-Z0-9.-]+)"  # domain
               r"(\.[a-zA-Z]{2,})"  # TLD
               r"(:\d+)?(/.*)?$")  # optional port and path
    return re.match(pattern, url) is not None

def validate_password(password):
    # Password must be at least 8 characters, contain at least one uppercase letter,
    # one lowercase letter, one digit, and one special character
    pattern = (r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)"
               r"(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$")
    return re.match(pattern, password) is not None

if __name__ == "__main__":
    emails = ["test@example.com", "invalid-email@", "user.name@domain.co"]
    phones = ["123-456-7890", "(123)456-7890", "1234567890", "123.456.7890", "123-45-6789"]
    urls = ["http://example.com", "https://www.example.com/path", "www.example.com", "example"]
    passwords = ["Password1!", "password", "PASSWORD123!", "Pass1!", "Valid$Pass123"]

    print("Email Validation:")
    for email in emails:
        print(f"{email}: {validate_email(email)}")

    print("\nPhone Validation:")
    for phone in phones:
        print(f"{phone}: {validate_phone(phone)}")

    print("\nURL Validation:")
    for url in urls:
        print(f"{url}: {validate_url(url)}")

    print("\nPassword Validation:")
    for pwd in passwords:
        print(f"{pwd}: {validate_password(pwd)}")
