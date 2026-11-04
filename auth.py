import sqlite3
import hashlib


def register():
    print("\n========== USER REGISTRATION ==========")

    name = input("Enter your name: ")
    email = input("Enter your email: ")
    password = input("Create password: ")

    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    conn = sqlite3.connect("healthpulse.db")
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (name, email, hashed_password)
        )

        conn.commit()
        print("\nRegistration successful!")

    except sqlite3.IntegrityError:
        print("\nEmail already exists. Please try another email.")

    conn.close()


def login():
    print("\n========== USER LOGIN ==========")

    email = input("Enter your email: ")
    password = input("Enter your password: ")

    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    conn = sqlite3.connect("healthpulse.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, name FROM users WHERE email=? AND password=?",
        (email, hashed_password)
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        print(f"\nWelcome, {user[1]}!")
        return user[0]

    print("\nInvalid email or password.")
    return None 