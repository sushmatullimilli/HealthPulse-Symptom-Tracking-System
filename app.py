
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from datetime import date
import sqlite3
import hashlib
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "healthpulse-dev-key-change-before-deployment")

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "healthpulse.db")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def login_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return func(*args, **kwargs)
    return wrapper


def create_tables():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS symptoms (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            symptom_name TEXT NOT NULL,
            severity TEXT NOT NULL,
            date TEXT NOT NULL,
            duration TEXT,
            notes TEXT
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def home():
    if "user_id" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not name or not email or len(password) < 8:
            flash("Enter all details. Password must contain at least 8 characters.")
            return render_template("register.html")

        conn = get_db()
        try:
            conn.execute(
                "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                (name, email, generate_password_hash(password))
            )
            conn.commit()
            flash("Registration successful! Please log in.")
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            flash("This email is already registered.")
        finally:
            conn.close()

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE email = ?", (email,)
        ).fetchone()

        if user:
            stored_password = user["password"]
            valid = False

            # Support existing SHA-256 accounts
            if stored_password == hashlib.sha256(password.encode()).hexdigest():
                valid = True
                conn.execute(
                    "UPDATE users SET password = ? WHERE id = ?",
                    (generate_password_hash(password), user["id"])
                )
                conn.commit()

            # Support securely hashed accounts
            elif check_password_hash(stored_password, password):
                valid = True

            if valid:
                session.clear()
                session["user_id"] = user["id"]
                session["user_name"] = user["name"]
                conn.close()
                return redirect(url_for("dashboard"))

        conn.close()
        flash("Invalid email or password.")

    return render_template("login.html")


@app.route("/dashboard")
@login_required
def dashboard():
    conn = get_db()
    user_id = session["user_id"]

    records = conn.execute("""
        SELECT * FROM symptoms
        WHERE user_id = ?
        ORDER BY date DESC, id DESC
    """, (user_id,)).fetchall()

    today_count = sum(1 for r in records if r["date"] == str(date.today()))
    severe_count = sum(1 for r in records if r["severity"] == "Severe")

    conn.close()

    return render_template(
        "dashboard.html",
        records=records,
        total=len(records),
        today=today_count,
        severe=severe_count,
        user_name=session["user_name"]
    )


@app.route("/add-symptom", methods=["POST"])
@login_required
def add_symptom():
    name = request.form.get("name", "").strip()
    severity = request.form.get("level", "").strip().capitalize()
    symptom_date = request.form.get("date", "").strip()
    duration = request.form.get("duration", "").strip()
    notes = request.form.get("notes", "").strip()

    if not name or severity not in ["Mild", "Moderate", "Severe"]:
        flash("Please enter a symptom name and valid severity.")
        return redirect(url_for("dashboard"))

    try:
        date.fromisoformat(symptom_date)
    except ValueError:
        flash("Please enter a valid date.")
        return redirect(url_for("dashboard"))

    conn = get_db()
    conn.execute("""
        INSERT INTO symptoms
        (user_id, symptom_name, severity, date, duration, notes)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        session["user_id"], name, severity,
        symptom_date, duration, notes
    ))
    conn.commit()
    conn.close()

    flash("Symptom saved successfully!")
    return redirect(url_for("dashboard"))


@app.route("/delete-symptom/<int:symptom_id>", methods=["POST"])
@login_required
def delete_symptom(symptom_id):
    conn = get_db()
    conn.execute(
        "DELETE FROM symptoms WHERE id = ? AND user_id = ?",
        (symptom_id, session["user_id"])
    )
    conn.commit()
    conn.close()

    flash("Symptom record deleted if it belonged to your account.")
    return redirect(url_for("dashboard"))


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    create_tables()
    app.run(debug=True)
