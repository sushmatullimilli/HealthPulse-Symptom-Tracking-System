import sqlite3
from datetime import date


def add_symptom(user_id):
    print("\n========== ADD SYMPTOM ==========")

    symptom_name = input("Enter symptom name: ").strip()

    print("\nSeverity:")
    print("1. Mild")
    print("2. Moderate")
    print("3. Severe")

    severity_options = {
        "1": "Mild",
        "2": "Moderate",
        "3": "Severe"
    }

    severity_choice = input("Choose severity: ").strip().lower()

    if severity_choice in ("mild", "moderate", "severe"):
        severity = severity_choice.capitalize()
    else:
        severity = severity_options.get(severity_choice)

    if not severity:
        print("Invalid severity choice.")
        return

    symptom_date = input(
        "Enter date (YYYY-MM-DD) or press Enter for today: "
    ).strip()

    if not symptom_date:
        symptom_date = str(date.today())

    duration = input("Enter duration: ").strip()
    notes = input("Enter additional notes: ").strip()

    conn = sqlite3.connect("healthpulse.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO symptoms
        (user_id, symptom_name, severity, date, duration, notes)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (user_id, symptom_name, severity, symptom_date, duration, notes))

    conn.commit()
    conn.close()

    print("\nSymptom record added successfully!")


def view_symptoms(user_id):
    print("\n========== SYMPTOM HISTORY ==========")

    conn = sqlite3.connect("healthpulse.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, symptom_name, severity, date, duration, notes
        FROM symptoms
        WHERE user_id = ?
        ORDER BY date DESC
    """, (user_id,))

    records = cursor.fetchall()
    conn.close()

    if not records:
        print("No symptom records found.")
        return False

    for record in records:
        print("\nRecord ID:", record[0])
        print("Symptom:", record[1])
        print("Severity:", record[2])
        print("Date:", record[3])
        print("Duration:", record[4])
        print("Notes:", record[5])
        print("------------------------------------")

    return True


def delete_symptom(user_id):
    if not view_symptoms(user_id):
        return

    symptom_id = input("\nEnter the Record ID to delete: ").strip()

    if not symptom_id.isdigit():
        print("Please enter a valid record ID.")
        return

    conn = sqlite3.connect("healthpulse.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM symptoms WHERE id = ? AND user_id = ?",
        (int(symptom_id), user_id)
    )

    if cursor.rowcount > 0:
        print("\nSymptom record deleted successfully!")
    else:
        print("\nRecord not found.")

    conn.commit()
    conn.close() 