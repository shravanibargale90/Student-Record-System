# StudentS – Student Record Management System

StudentS is a simple **Python Flask web application** used to manage student academic records. It provides a browser-based login page and a dashboard where users can add, view, search, update, and delete student details.

## Default Login Credentials

Use these credentials to sign in for the first time:

| Field | Value |
|---|---|
| Username | `admin` |
| Password | `admin123` |

**Security note:** These are demo credentials. Change the username, password, and `app.secret_key` in `app.py` before deploying the application publicly.

## Preloaded Student Records

The application automatically creates four sample student records the first time the database is initialized.

| Student ID | Student Name |
|---|---|
| 101 | Shravani |
| 102 | Sakshi |
| 103 | Pragati |
| 104 | Komal |

After logging in, edit each record to enter the student's age, branch, and subject marks.

## Main Features

- Login and logout
- Dashboard showing student records
- Add new student records
- View all student records
- Search students by ID or name
- Update student information and marks
- Delete student records
- Store marks for five subjects:
  - Mathematics
  - Physics
  - Chemistry
  - Computer Science
  - English
- Automatically calculate percentage and grade
- Display class average and class topper
- Save records in an SQLite database
- Responsive web interface

## Grade Calculation

The application calculates the average percentage from the five subject marks and assigns a grade using this scale:

| Percentage | Grade |
|---|---|
| 90% and above | O |
| 75% to below 90% | A |
| 60% to below 75% | B |
| 50% to below 60% | C |
| 40% to below 50% | D |
| Below 40% | F |

## Technologies Used

- **Python** – application programming
- **Flask** – web framework
- **SQLite** – database
- **HTML** – page structure
- **CSS** – page styling

## Project Folder Structure

All project files are kept in the same folder:

```text
StudentS-Python/
├── app.py
├── requirements.txt
└── README.md
```

The `students.db` file is generated automatically when the application runs for the first time.

## Installation and Setup

### Requirements

- Python 3.9 or later
- pip (Python package installer)
- A web browser

### Step 1: Open the project folder

Extract the project ZIP file and open the `StudentS-Python` folder in Command Prompt or a terminal.

### Step 2: Install the required package

```bash
pip install -r requirements.txt
```

### Step 3: Run the application

```bash
python app.py
```

### Step 4: Open the application

Open your browser and visit:

```text
http://127.0.0.1:5000
```

Log in with the default credentials shown above.

## Database

Student information is stored in the SQLite database file named `students.db`. The application creates this file automatically. Keep this file if you want to retain the records you have entered.

## Important Notes

- The four preloaded records are sample records.
- Their age, branch, and subject marks can be updated from the dashboard.
- Do not delete `students.db` unless you want to reset the stored student data. If the database is deleted, the application will create a new database and add the four sample records again.
- This Flask application needs a Python-compatible server to run. It cannot run directly as a backend application on GitHub Pages.

## Developer

Created by **Shravani**.

---

*StudentS is an educational/demo project for learning Python, Flask, and database-based student record management.*
