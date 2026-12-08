# CODTECH Task 1 - Password Manager with Encryption
# Author: KusumaVarshini22

import os
import json
from cryptography.fernet import Fernet

KEY_FILE = "key.key"
DATA_FILE = "passwords.json"

# Generate / Load Key
def load_key():
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "rb") as f:
            return f.read()
    else:
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)
        return key

KEY = load_key()
cipher = Fernet(KEY)

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def encrypt(text):
    return cipher.encrypt(text.encode()).decode()

def decrypt(token):
    return cipher.decrypt(token.encode()).decode()

def add_password():
    site = input("Website/App: ")
    username = input("Username/Email: ")
    password = input("Password: ")
    data = load_data()
    data[site] = {"username": username, "password": encrypt(password)}
    save_data(data)
    print("Password saved securely!")

def view_passwords():
    data = load_data()
    if not data:
        print("No passwords saved yet.")
        return
    for site, info in data.items():
        print(f"\nSite: {site}")
        print(f"Username: {info['username']}")
        print(f"Password: {decrypt(info['password'])}")

def main():
    while True:
        print("\n--- PASSWORD MANAGER ---")
        print("1. Add Password")
        print("2. View Passwords")
        print("3. Exit")
        choice = input("Choose (1/2/3): ")
        if choice == "1":
            add_password()
        elif choice == "2":
            view_passwords()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
