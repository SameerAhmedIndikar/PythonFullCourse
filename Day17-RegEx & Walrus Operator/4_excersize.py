# 4_excersize.py
# 10 Regex Problem Questions with Answer Code in Python

import re

# 1. Validate a date in YYYY-MM-DD format
# Question: Write a function to validate dates in the format YYYY-MM-DD.
def validate_date(date):
    pattern = r"^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$"
    return re.match(pattern, date) is not None

# 2. Extract all hashtags from a text
# Question: Write a function to extract all hashtags from a given string.
def extract_hashtags(text):
    pattern = r"#(\w+)"
    return re.findall(pattern, text)

# 3. Validate a hexadecimal color code
# Question: Write a function to validate hex color codes like #FFF, #ffffff.
def validate_hex_color(code):
    pattern = r"^#([A-Fa-f0-9]{6}|[A-Fa-f0-9]{3})$"
    return re.match(pattern, code) is not None

# 4. Extract all email addresses from a text
# Question: Write a function to extract all email addresses from a string.
def extract_emails(text):
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return re.findall(pattern, text)

# 5. Validate a US ZIP code (5 digits or 5 digits-4 digits)
# Question: Write a function to validate US ZIP codes.
def validate_zip(zip_code):
    pattern = r"^\d{5}(-\d{4})?$"
    return re.match(pattern, zip_code) is not None

# 6. Extract all words starting with a capital letter
# Question: Write a function to extract all words that start with a capital letter.
def extract_capital_words(text):
    pattern = r"\b[A-Z][a-z]*\b"
    return re.findall(pattern, text)

# 7. Validate a time in 24-hour HH:MM format
# Question: Write a function to validate time in 24-hour format HH:MM.
def validate_time(time):
    pattern = r"^(?:[01]\d|2[0-3]):[0-5]\d$"
    return re.match(pattern, time) is not None

# 8. Extract all numbers from a string
# Question: Write a function to extract all integer numbers from a string.
def extract_numbers(text):
    pattern = r"\b\d+\b"
    return re.findall(pattern, text)

# 9. Validate a simple IPv4 address
# Question: Write a function to validate IPv4 addresses.
def validate_ipv4(ip):
    pattern = (r"^((25[0-5]|2[0-4]\d|1\d{2}|[1-9]?\d)\.){3}"
               r"(25[0-5]|2[0-4]\d|1\d{2}|[1-9]?\d)$")
    return re.match(pattern, ip) is not None

# 10. Extract all words of length 4
# Question: Write a function to extract all words of exactly 4 letters.
def extract_four_letter_words(text):
    pattern = r"\b\w{4}\b"
    return re.findall(pattern, text)

if __name__ == "__main__":
    # Test cases for each problem

    print("1. Date Validation:")
    dates = ["2023-04-15", "2023-13-01", "2023-02-30", "2023-12-31"]
    for d in dates:
        print(f"{d}: {validate_date(d)}")

    print("\n2. Extract Hashtags:")
    text = "This is a #test with #multiple #hashtags in a #sentence."
    print(extract_hashtags(text))

    print("\n3. Hex Color Validation:")
    colors = ["#FFF", "#ff0044", "#123abz", "123456"]
    for c in colors:
        print(f"{c}: {validate_hex_color(c)}")

    print("\n4. Extract Emails:")
    email_text = "Contact us at support@example.com or sales@company.org."
    print(extract_emails(email_text))

    print("\n5. ZIP Code Validation:")
    zips = ["12345", "12345-6789", "1234", "123456"]
    for z in zips:
        print(f"{z}: {validate_zip(z)}")

    print("\n6. Extract Capital Words:")
    cap_text = "Alice and Bob went to New York City."
    print(extract_capital_words(cap_text))

    print("\n7. Time Validation:")
    times = ["23:59", "00:00", "12:30", "24:00", "12:60"]
    for t in times:
        print(f"{t}: {validate_time(t)}")

    print("\n8. Extract Numbers:")
    num_text = "There are 12 apples and 30 bananas."
    print(extract_numbers(num_text))

    print("\n9. IPv4 Validation:")
    ips = ["192.168.1.1", "255.255.255.255", "256.100.50.0", "192.168.1"]
    for ip in ips:
        print(f"{ip}: {validate_ipv4(ip)}")

    print("\n10. Extract Four Letter Words:")
    four_letter_text = "This text has some four word test cases."
    print(extract_four_letter_words(four_letter_text))
