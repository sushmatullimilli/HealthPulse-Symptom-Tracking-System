from database import create_tables
from auth import register, login
from symptoms import add_symptom, view_symptoms, delete_symptom


def main():

    create_tables()

    current_user = None

    while True:

        print("\n====================================")
        print("       HEALTHPULSE SYSTEM")
        print("    Symptom Tracking Application")
        print("====================================")

        print("\n1. Register")
        print("2. Login")
        print("3. Add Symptom")
        print("4. View Symptom History")
        print("5. Delete Symptom")
        print("6. Logout")
        print("7. Exit")

        if current_user:
            print("\nLogged in as:", current_user[1])
        else:
            print("\nPlease login to manage symptoms.")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            register()

        elif choice == "2":
            user_id = login()

            if user_id:
                current_user = (user_id, get_user_name(user_id))

        elif choice == "3":
            if current_user:
                add_symptom(current_user[0])
            else:
                print("\nPlease login first.")

        elif choice == "4":
            if current_user:
                view_symptoms(current_user[0])
            else:
                print("\nPlease login first.")

        elif choice == "5":
            if current_user:
                delete_symptom(current_user[0])
            else:
                print("\nPlease login first.")

        elif choice == "6":
            current_user = None
            print("\nLogged out successfully!")

        elif choice == "7":
            print("\nThank you for using HealthPulse!")
            break

        else:
            print("\nInvalid choice. Please try again.")


def get_user_name(user_id):
    import sqlite3

    conn = sqlite3.connect("healthpulse.db")
    cursor = conn.cursor()

    cursor.execute("SELECT name FROM users WHERE id = ?", (user_id,))
    result = cursor.fetchone()

    conn.close()

    return result[0] if result else "User"


if __name__ == "__main__":
    main() 