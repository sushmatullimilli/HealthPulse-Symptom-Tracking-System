# HealthPulse – Symptom Tracking Application

## About the Project
HealthPulse is a console-based Python application that helps users record, manage, and track their health symptoms.

Users can register, log in, add symptom details, view their symptom history, and delete records.

## Features
- User Registration
- Secure Login with Password Hashing
- Add Symptom Details
- Select Symptom Severity (Mild, Moderate, Severe)
- Record Date and Duration
- Add Additional Notes
- View Symptom History
- Delete Symptom Records
- SQLite Database Storage

## Technologies Used
- Python
- SQLite
- VS Code

## Project Structure
```text
HealthPulse/
│
├── main.py
├── database.py
├── auth.py
├── symptoms.py
├── requirements.txt
├── README.md
├── .gitignore
└── healthpulse.db (created automatically)
```

## How to Run

1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python main.py
```

## Database
SQLite is used to store user details and symptom records.

## Disclaimer
HealthPulse is an educational symptom-tracking application. It does not provide medical diagnosis or replace professional medical advice.

## Developed For
Academic Project – B.Tech Computer Science and Engineering 