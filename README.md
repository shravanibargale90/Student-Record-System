# StudentS — Python Student Record Management System

A Python Flask application for managing student records with a browser-based login page, dashboard, search, editing, deletion, and automatic grade calculation.

## Default Login

- Username: `admin`
- Password: `admin123`

Change the default credentials and `app.secret_key` in `app.py` before any public deployment.

## Preloaded Students

- 101 — Shravani
- 102 — Sakshi
- 103 — Pragati
- 104 — Komal

Update their age, branch and subject marks after logging in.

## Features

- Login and logout
- Add, display, search, update and delete student records
- Five subject marks
- Automatic percentage and grade calculation
- Class average and topper summary
- SQLite database storage
- Responsive dark interface

## Run

Install Python 3.9 or later, then open a terminal in this folder:

```bash
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

The `students.db` database is created automatically when the application starts.

## Files

All project files are in this same folder:

```text
StudentS-Python/
├── app.py
├── requirements.txt
└── README.md
```

## Technologies

Python, Flask, SQLite, HTML and CSS.

## Developer

Created by Shravani

> This is a learning/demo project. The default login is intentionally simple and should be strengthened before real-world use.
