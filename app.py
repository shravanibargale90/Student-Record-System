from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
from functools import wraps

app = Flask(__name__)
app.secret_key = "students-change-this-secret-key"
DB_NAME = "students.db"

DEFAULT_USERNAME = "admin"
DEFAULT_PASSWORD = "admin123"

def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def grade_for(percent):
    if percent >= 90: return "O"
    if percent >= 75: return "A"
    if percent >= 60: return "B"
    if percent >= 50: return "C"
    if percent >= 40: return "D"
    return "F"

def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER DEFAULT 0,
            branch TEXT DEFAULT '',
            math REAL DEFAULT 0,
            physics REAL DEFAULT 0,
            chemistry REAL DEFAULT 0,
            computer_science REAL DEFAULT 0,
            english REAL DEFAULT 0
        )
    """)
    existing = conn.execute("SELECT COUNT(*) FROM students").fetchone()[0]
    if existing == 0:
        starter_students = [
            (101, "Shravani", 0, "", 0, 0, 0, 0, 0),
            (102, "Sakshi", 0, "", 0, 0, 0, 0, 0),
            (103, "Pragati", 0, "", 0, 0, 0, 0, 0),
            (104, "Komal", 0, "", 0, 0, 0, 0, 0)
        ]
        conn.executemany("""
            INSERT INTO students
            (id, name, age, branch, math, physics, chemistry, computer_science, english)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, starter_students)
    conn.commit()
    conn.close()

def login_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not session.get("logged_in"):
            return redirect(url_for("login"))
        return func(*args, **kwargs)
    return wrapper

def student_values(row):
    marks = [row["math"], row["physics"], row["chemistry"], row["computer_science"], row["english"]]
    percentage = sum(marks) / 5
    return percentage, grade_for(percentage)

@app.route("/", methods=["GET"])
def home():
    if session.get("logged_in"):
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if username == DEFAULT_USERNAME and password == DEFAULT_PASSWORD:
            session["logged_in"] = True
            session["username"] = username
            return redirect(url_for("dashboard"))
        flash("Invalid username or password.")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/dashboard")
@login_required
def dashboard():
    conn = get_db()
    rows = conn.execute("SELECT * FROM students ORDER BY id").fetchall()
    conn.close()
    students = []
    for row in rows:
        percent, grade = student_values(row)
        students.append({"row": row, "percentage": percent, "grade": grade})
    completed = [s for s in students if any([s["row"][k] for k in ("math", "physics", "chemistry", "computer_science", "english")])]
    average = sum(s["percentage"] for s in completed) / len(completed) if completed else 0
    topper = max(completed, key=lambda s: s["percentage"]) if completed else None
    return render_template("dashboard.html", students=students, total=len(students), average=average, topper=topper)

@app.route("/add", methods=["GET", "POST"])
@login_required
def add_student():
    if request.method == "POST":
        try:
            student_id = int(request.form["id"])
            name = request.form["name"].strip()
            age = int(request.form.get("age") or 0)
            branch = request.form.get("branch", "").strip()
            marks = [float(request.form.get(key) or 0) for key in ("math", "physics", "chemistry", "computer_science", "english")]
            if not name or age < 0 or any(mark < 0 or mark > 100 for mark in marks):
                raise ValueError
            conn = get_db()
            conn.execute("""
                INSERT INTO students
                (id, name, age, branch, math, physics, chemistry, computer_science, english)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (student_id, name, age, branch, *marks))
            conn.commit()
            conn.close()
            flash("Student added successfully.")
            return redirect(url_for("dashboard"))
        except sqlite3.IntegrityError:
            flash("This student ID already exists.")
        except (ValueError, KeyError):
            flash("Please enter valid details. Marks must be between 0 and 100.")
    return render_template("student_form.html", student=None, page_title="Add Student")

@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
@login_required
def edit_student(student_id):
    conn = get_db()
    student = conn.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
    if student is None:
        conn.close()
        flash("Student record not found.")
        return redirect(url_for("dashboard"))
    if request.method == "POST":
        try:
            name = request.form["name"].strip()
            age = int(request.form.get("age") or 0)
            branch = request.form.get("branch", "").strip()
            marks = [float(request.form.get(key) or 0) for key in ("math", "physics", "chemistry", "computer_science", "english")]
            if not name or age < 0 or any(mark < 0 or mark > 100 for mark in marks):
                raise ValueError
            conn.execute("""
                UPDATE students SET name=?, age=?, branch=?, math=?, physics=?, chemistry=?, computer_science=?, english=?
                WHERE id=?
            """, (name, age, branch, *marks, student_id))
            conn.commit()
            conn.close()
            flash("Student record updated.")
            return redirect(url_for("dashboard"))
        except (ValueError, KeyError):
            flash("Please enter valid details. Marks must be between 0 and 100.")
    conn.close()
    return render_template("student_form.html", student=student, page_title="Edit Student")

@app.route("/delete/<int:student_id>", methods=["POST"])
@login_required
def delete_student(student_id):
    conn = get_db()
    conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    conn.close()
    flash("Student record deleted.")
    return redirect(url_for("dashboard"))

@app.route("/search")
@login_required
def search():
    term = request.args.get("q", "").strip()
    conn = get_db()
    rows = conn.execute("SELECT * FROM students WHERE CAST(id AS TEXT) LIKE ? OR name LIKE ? ORDER BY id",
                        (f"%{term}%", f"%{term}%")).fetchall()
    conn.close()
    students = []
    for row in rows:
        percent, grade = student_values(row)
        students.append({"row": row, "percentage": percent, "grade": grade})
    return render_template("search.html", students=students, term=term)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
