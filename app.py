from flask import Flask, request, redirect, url_for, session, flash, render_template_string
import sqlite3
from functools import wraps

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DB_NAME = "students.db"
DEFAULT_USERNAME = "admin"
DEFAULT_PASSWORD = "admin123"

STYLE = """
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
:root{--bg:#0b0d12;--panel:#151b25;--line:#2a3341;--text:#f4f5f7;--muted:#929dad;--gold:#e7bd72;--pink:#e18aa5;--green:#8bd6b0}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(circle at 80% 0%,#20202a 0,transparent 32%),var(--bg);color:var(--text);font-family:'DM Sans',sans-serif;min-height:100vh}
header{height:70px;padding:0 5%;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid var(--line)}.brand{font:800 25px Manrope;color:var(--gold);text-decoration:none}nav{display:flex;gap:22px}nav a,a{color:var(--gold);text-decoration:none;font-size:13px}
main{width:min(1120px,90%);margin:42px auto 65px}h1,h2{font-family:Manrope;margin:5px 0 9px}h1{font-size:32px}.muted{color:var(--muted);margin:0}.eyebrow{color:var(--pink);letter-spacing:2px;font-size:10px;font-weight:700}
button,.btn{border:0;border-radius:8px;padding:11px 16px;font-weight:700;cursor:pointer;text-decoration:none;display:inline-block}.primary{background:linear-gradient(110deg,var(--gold),#f0d59e);color:#17130d}.secondary{background:#283140;color:#fff}.danger{background:none;color:#ed91a1;padding:0}
input{width:100%;background:#0d1119;border:1px solid #303949;border-radius:8px;color:white;padding:12px;margin:7px 0 17px}label{display:block;color:#b9c1ce;font-size:12px}
.panel,.stat{background:linear-gradient(145deg,#191f2b,#121720);border:1px solid var(--line);border-radius:14px;padding:20px;margin:18px 0}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.stat span{display:block;color:var(--muted);font-size:12px}.stat strong{display:block;color:var(--gold);font:700 26px Manrope;margin-top:10px}
table{width:100%;border-collapse:collapse;min-width:700px}th,td{text-align:left;padding:13px;border-bottom:1px solid #29313d;font-size:13px}th{color:var(--muted);font-size:11px;text-transform:uppercase}.table-wrap{overflow:auto}.grade{color:var(--green);font-weight:700}.actions{display:flex;gap:12px;align-items:center}.actions form{margin:0}.flash{background:#332a1b;border:1px solid #705b32;color:#f1d49b;padding:12px;border-radius:8px}
.login{width:min(420px,100%);margin:7vh auto;padding:35px;background:var(--panel);border:1px solid var(--line);border-radius:18px}.credentials{background:#0e131c;padding:13px;border-radius:8px;color:var(--muted);font-size:12px;line-height:1.8}
.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}.form-actions{display:flex;justify-content:flex-end;gap:10px;margin-top:15px}footer{text-align:center;color:#626d7d;padding:25px;border-top:1px solid var(--line);font-size:11px}
@media(max-width:700px){.stats,.grid{grid-template-columns:1fr}header{padding:0 5%}nav{gap:10px}main{margin-top:28px}.login{padding:25px}}
"""

BASE = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>StudentS | Student Record System</title><style>""" + STYLE + """</style></head><body><header><a class="brand" href="/">StudentS</a>{% if session.get('logged_in') %}<nav><a href="/dashboard">Dashboard</a><a href="/add">Add Student</a><a href="/logout">Logout</a></nav>{% endif %}</header><main>{% with messages=get_flashed_messages() %}{% for message in messages %}<div class="flash">{{message}}</div>{% endfor %}{% endwith %}{% block content %}{% endblock %}</main><footer>StudentS · Student Record Management System</footer></body></html>"""

LOGIN = """{% extends base %}{% block content %}<section class="login"><p class="eyebrow">STUDENT MANAGEMENT</p><h1>Welcome back</h1><p class="muted">Sign in to manage student records.</p><form method="post"><label>Username</label><input name="username" required placeholder="Enter username"><label>Password</label><input type="password" name="password" required placeholder="Enter password"><button class="primary" style="width:100%">Login</button></form><div class="credentials"><b>Default Login</b><br>Username: admin<br>Password: admin123</div></section>{% endblock %}"""

DASH = """{% extends base %}{% block content %}<p class="eyebrow">OVERVIEW</p><h1>Student Dashboard</h1><p class="muted">Manage and track student academic records.</p><p><a class="btn primary" href="/add">+ Add Student</a></p><section class="stats"><div class="stat"><span>Total Students</span><strong>{{total}}</strong></div><div class="stat"><span>Class Average</span><strong>{{'%.1f'|format(avg)}}%</strong></div><div class="stat"><span>Class Topper</span><strong>{{topper or '—'}}</strong></div></section><form method="get" action="/search" style="display:flex;gap:10px"><input name="q" placeholder="Search by ID or name"><button class="secondary">Search</button></form><section class="panel"><h2>Student Records</h2><div class="table-wrap"><table><tr><th>ID</th><th>Name</th><th>Age</th><th>Branch</th><th>Percentage</th><th>Grade</th><th>Actions</th></tr>{% for s in students %}<tr><td>{{s.id}}</td><td>{{s.name}}</td><td>{{s.age or '—'}}</td><td>{{s.branch or '—'}}</td><td>{{'%.2f'|format(s.percentage)}}%</td><td class="grade">{{s.grade}}</td><td class="actions"><a href="/edit/{{s.id}}">Edit</a><form method="post" action="/delete/{{s.id}}" onsubmit="return confirm('Delete this student?')"><button class="danger">Delete</button></form></td></tr>{% else %}<tr><td colspan="7">No student records.</td></tr>{% endfor %}</table></div></section><p class="muted">Preloaded records: Shravani, Sakshi, Pragati and Komal. Edit each record to enter details and marks.</p>{% endblock %}"""

FORM = """{% extends base %}{% block content %}<p class="eyebrow">STUDENT DETAILS</p><h1>{{title}}</h1><p class="muted">Enter student information and marks for five subjects.</p><form method="post" class="panel"><div class="grid"><div><label>Student ID</label><input name="id" type="number" min="1" value="{{s.id if s else ''}}" {% if s %}readonly{% else %}required{% endif %}></div><div><label>Full Name</label><input name="name" value="{{s.name if s else ''}}" required></div><div><label>Age</label><input name="age" type="number" min="1" value="{{s.age if s and s.age else ''}}"></div><div><label>Branch</label><input name="branch" value="{{s.branch if s else ''}}" placeholder="e.g. AIDS"></div>{% for key,label in fields %}<div><label>{{label}}</label><input name="{{key}}" type="number" min="0" max="100" step="0.01" value="{{s[key] if s else 0}}"></div>{% endfor %}</div><div class="form-actions"><a class="btn secondary" href="/dashboard">Cancel</a><button class="primary">Save Record</button></div></form>{% endblock %}"""

SEARCH = """{% extends base %}{% block content %}<p class="eyebrow">SEARCH</p><h1>Search Results</h1><p class="muted">Results for {{term}}</p><section class="panel"><div class="table-wrap"><table><tr><th>ID</th><th>Name</th><th>Age</th><th>Branch</th><th>Percentage</th><th>Grade</th><th>Action</th></tr>{% for s in students %}<tr><td>{{s.id}}</td><td>{{s.name}}</td><td>{{s.age or '—'}}</td><td>{{s.branch or '—'}}</td><td>{{'%.2f'|format(s.percentage)}}%</td><td>{{s.grade}}</td><td><a href="/edit/{{s.id}}">Edit</a></td></tr>{% else %}<tr><td colspan="7">No matching students found.</td></tr>{% endfor %}</table></div></section><a class="btn secondary" href="/dashboard">Back to Dashboard</a>{% endblock %}"""

def page(template, **context):
    return render_template_string(template, base=BASE, **context)

def db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def grade(p):
    return "O" if p >= 90 else "A" if p >= 75 else "B" if p >= 60 else "C" if p >= 50 else "D" if p >= 40 else "F"

def make_student(row):
    item = dict(row)
    item["percentage"] = sum(item[k] for k in ("math","physics","chemistry","computer_science","english")) / 5
    item["grade"] = grade(item["percentage"])
    return item

def init_db():
    con = db()
    con.execute("""CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY,name TEXT NOT NULL,age INTEGER DEFAULT 0,branch TEXT DEFAULT '',math REAL DEFAULT 0,physics REAL DEFAULT 0,chemistry REAL DEFAULT 0,computer_science REAL DEFAULT 0,english REAL DEFAULT 0)""")
    if con.execute("SELECT COUNT(*) FROM students").fetchone()[0] == 0:
        con.executemany("INSERT INTO students VALUES(?,?,?,?,?,?,?,?,?)", [
            (101,"Shravani",0,"",0,0,0,0,0),(102,"Sakshi",0,"",0,0,0,0,0),
            (103,"Pragati",0,"",0,0,0,0,0),(104,"Komal",0,"",0,0,0,0,0)])
    con.commit()
    con.close()

def protected(fn):
    @wraps(fn)
    def check(*args, **kwargs):
        if not session.get("logged_in"):
            return redirect(url_for("login"))
        return fn(*args, **kwargs)
    return check

FIELDS = [("math","Mathematics"),("physics","Physics"),("chemistry","Chemistry"),("computer_science","Computer Science"),("english","English")]

@app.route("/")
def home():
    return redirect(url_for("dashboard") if session.get("logged_in") else url_for("login"))

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        if request.form.get("username") == DEFAULT_USERNAME and request.form.get("password") == DEFAULT_PASSWORD:
            session["logged_in"] = True
            return redirect(url_for("dashboard"))
        flash("Invalid username or password.")
    return page(LOGIN)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/dashboard")
@protected
def dashboard():
    con = db()
    students = [make_student(r) for r in con.execute("SELECT * FROM students ORDER BY id").fetchall()]
    con.close()
    completed = [s for s in students if any(s[k] for k,_ in FIELDS)]
    avg = sum(s["percentage"] for s in completed)/len(completed) if completed else 0
    topper = max(completed,key=lambda s:s["percentage"])["name"] if completed else None
    return page(DASH, students=students,total=len(students),avg=avg,topper=topper)

def save_form(form, student_id=None):
    name = form.get("name","").strip()
    age = int(form.get("age") or 0)
    branch = form.get("branch","").strip()
    marks = [float(form.get(k) or 0) for k,_ in FIELDS]
    if not name or age < 0 or any(x < 0 or x > 100 for x in marks):
        raise ValueError
    con = db()
    if student_id is None:
        con.execute("INSERT INTO students VALUES(?,?,?,?,?,?,?,?,?)",(int(form["id"]),name,age,branch,*marks))
    else:
        con.execute("UPDATE students SET name=?,age=?,branch=?,math=?,physics=?,chemistry=?,computer_science=?,english=? WHERE id=?",(name,age,branch,*marks,student_id))
    con.commit()
    con.close()

@app.route("/add",methods=["GET","POST"])
@protected
def add():
    if request.method == "POST":
        try:
            save_form(request.form)
            flash("Student added successfully.")
            return redirect(url_for("dashboard"))
        except sqlite3.IntegrityError:
            flash("This student ID already exists.")
        except (ValueError,KeyError):
            flash("Enter valid details. Marks must be between 0 and 100.")
    return page(FORM,title="Add Student",s=None,fields=FIELDS)

@app.route("/edit/<int:sid>",methods=["GET","POST"])
@protected
def edit(sid):
    con=db()
    s=con.execute("SELECT * FROM students WHERE id=?",(sid,)).fetchone()
    con.close()
    if not s:
        flash("Student record not found.")
        return redirect(url_for("dashboard"))
    if request.method=="POST":
        try:
            save_form(request.form,sid)
            flash("Student record updated.")
            return redirect(url_for("dashboard"))
        except (ValueError,KeyError):
            flash("Enter valid details. Marks must be between 0 and 100.")
    return page(FORM,title="Edit Student",s=s,fields=FIELDS)

@app.route("/delete/<int:sid>",methods=["POST"])
@protected
def delete(sid):
    con=db()
    con.execute("DELETE FROM students WHERE id=?",(sid,))
    con.commit()
    con.close()
    flash("Student record deleted.")
    return redirect(url_for("dashboard"))

@app.route("/search")
@protected
def search():
    term=request.args.get("q","").strip()
    con=db()
    rows=con.execute("SELECT * FROM students WHERE CAST(id AS TEXT) LIKE ? OR name LIKE ? ORDER BY id",(f"%{term}%",f"%{term}%")).fetchall()
    con.close()
    return page(SEARCH,students=[make_student(r) for r in rows],term=term)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
