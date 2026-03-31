import json
import os
import uuid
import re

DATA_FILE = "url_data.json"

# Load existing data

def load_data():
    if not os.path.exists(DATA_FILE):
        return {}
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except:
        return {}

# Save data to file

def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

# Validate URL format

def is_valid_url(url):
    pattern = re.compile(
        r'^(https?:\/\/)?'  # http:// or https://
        r'([\da-z\.-]+)\.'  # domain
        r'([a-z\.]{2,6})'   # extension (ex: .com, .org, .in, etc.)
        r'([\/\w \.-]*)*\/?$'
    )
    return re.match(pattern, url)

# Generate short code

def generate_short_code():
    return str(uuid.uuid4())[:6]

# Shorten URL

def shorten_url(data):
    url = input("Enter URL: ").strip()

    if not is_valid_url(url):
        print("Invalid URL format")
        return

    # Check duplicate
    for key, value in data.items():
        if value == url:
            print(f"Already shortened: {key}")
            return

    short_code = generate_short_code()
    data[short_code] = url
    save_data(data)

    print(f"Short URL: {short_code}")

# Retrieve URL

def retrieve_url(data):
    code = input("Enter short code: ").strip()

    if code in data:
        print(f"Original URL: {data[code]}")
    else:
        print("Short code not found")

# Main Menu

def main():
    data = load_data()

    while True:
        print("\n--- URL Shortener ---")
        print("1. Shorten URL")
        print("2. Retrieve URL")
        print("3. Exit")

        choice = input("Choose option: ").strip()

        if choice == "1":
            shorten_url(data)
        elif choice == "2":
            retrieve_url(data)
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()