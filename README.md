# 🎓 StudentS — Student Record System

> A C program to store, display and manage student records using **structures** and **File I/O**.

![C](https://img.shields.io/badge/Language-C-blue?style=flat-square&logo=c)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=flat-square)
![Author](https://img.shields.io/badge/Author-Shravani-teal?style=flat-square)

---

## 🌐 Live Demo
👉 **[View StudentS Live](https://shravanibargale90.github.io/Student-Record-System/student_demo.html)**

---

## 📋 Features

- ➕ Add student records (ID, Name, Age, Branch, 5 Subject Marks)
- 📋 Display all records in a formatted table
- 🔍 Search by Student ID or Name
- ✏️ Update existing records
- 🗑️ Delete records with confirmation
- 🏆 Find class topper automatically
- 📊 Statistics — average, highest, lowest, grade distribution
- 💾 Persistent storage using binary File I/O (`students.dat`)
- ✅ Auto-calculated percentage and grade (O/A/B/C/D/F)

---

## 🗂️ Project Structure

```
students/
├── index.html          ← Interactive web demo (GitHub Pages)
├── student_records.c   ← Full C source code
└── README.md           ← Documentation
```

---

## ⚙️ How to Compile & Run

```bash
# Clone
git clone https://github.com/yourusername/students.git
cd students

# Compile
gcc -o students student_records.c

# Run
./students
```

---

## 💡 Key Concepts Used

**Structure Definition:**
```c
typedef struct {
    int   id;
    char  name[50];
    int   age;
    char  branch[30];
    float marks[5];
    float percentage;
    char  grade;
} Student;
```

**File I/O:**
```c
// Write to file
fwrite(students, sizeof(Student), count, fp);

// Read from file
fread(&students[count], sizeof(Student), 1, fp);
```

---

## 📊 Grade Scale

| Grade | Percentage |
|-------|-----------|
| O     | ≥ 90%     |
| A     | ≥ 75%     |
| B     | ≥ 60%     |
| C     | ≥ 50%     |
| D     | ≥ 40%     |
| F     | < 40%     |

---

## 👩‍💻 Author

**Shravani** — [@yourusername](https://github.com/yourusername)

*StudentS — Structures & File I/O · C Programming Project*
