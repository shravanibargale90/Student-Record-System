# StudentS — Python Student Record Management System

StudentS is a Python-based web application for managing student academic records. It uses Flask for the web interface and SQLite for persistent storage.

## Features

- Login page with default administrator credentials
- Dashboard with student count, class average and topper
- Add, view, search, edit and delete student records
- Five-subject marks entry
- Automatic percentage and grade calculation
- SQLite database storage
- Responsive dark-themed interface

## Preloaded Student Records

The first run creates these four student records:

- Shravani — ID 101
- Sakshi — ID 102
- Pragati — ID 103
- Komal — ID 104

Their age, branch and marks can be filled in after logging in.

## Default Login

| Field | Default value |
|---|---|
| Username | `admin` |
| Password | `admin123` |

Change the default credentials and Flask secret key before using this application outside a local demo.

## Grade Scale

| Grade | Percentage |
|---|---:|
| O | 90% and above |
| A | 75%–89.99% |
| B | 60%–74.99% |
| C | 50%–59.99% |
| D | 40%–49.99% |
| F | Below 40% |

## Requirements

- Python 3.9 or later
- Flask

## Run Locally

1. Extract the project ZIP.
2. Open a terminal in the project folder.
3. Install Flask:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the application:

   ```bash
   python app.py
   ```

5. Open `http://127.0.0.1:5000` in your browser.
6. Sign in with the default credentials above.

The SQLite database `students.db` is created automatically on the first run.

## Project Structure

```text
StudentS-Python/
├── app.py
├── requirements.txt
├── README.md
├── students.db          (created automatically)
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   ├── student_form.html
│   └── search.html
└── static/
    └── style.css
```

## Technologies

- Python
- Flask
- SQLite
- HTML
- CSS

## Developer

Created by Shravani

## Note

This is a learning/demo project. The default login is intentionally simple and is not suitable for production use without password hashing, stronger secret-key configuration, and additional security controls.
