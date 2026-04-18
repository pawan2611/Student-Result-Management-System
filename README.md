# 🎓 Student Result Management System

A command-line based Student Result Management System built in Python with SQLite database.

## 📋 Features

- **Admin Authentication** — Secure login with SHA256 password hashing
- **Student Management** — Add, view, update, delete student records
- **Result Calculation** — Automatic grade and percentage calculation
- **Search** — Search student by roll number
- **Subject Analysis** — Subject-wise average, highest and lowest marks
- **Export** — Export results to CSV file
- **Multi-Admin** — Add and remove multiple admin accounts
- **Logout System** — Secure logout with re-login option

## 🛠️ Tech Stack

- **Language:** Python 3.x
- **Database:** SQLite3
- **Libraries:** sqlite3, hashlib, csv (all built-in)

## 📁 Project Structure

student_result_system/  
│  
├── main.py &nbsp;&nbsp;&nbsp;&nbsp; # Main application file  
├── students.db &nbsp;&nbsp;&nbsp;&nbsp; # SQLite database (auto-created)  
├── README.md &nbsp;&nbsp;&nbsp;&nbsp; # Project documentation  
└── dist/  
└── main.exe &nbsp;&nbsp;&nbsp;&nbsp; # Standalone executable

## 🚀 How to Run

### Option 1 — Run Python file
```bash
python main.py
```

### Option 2 — Run EXE directly

## 🔐 Default Admin Credentials

| Username | Password |
|----------|----------|
| admin    | admin123 |

## 📊 Database Schema

students  
├── id (PRIMARY KEY)  
├── name  
├── roll_number (UNIQUE)  
├── marks_physics  
├── marks_chemistry  
├── marks_maths  
├── marks_english  
└── marks_computer  
admin  
├── id (PRIMARY KEY)  
├── username (UNIQUE)  
└── password (SHA256 hashed)

## 🎯 Concepts Covered

- CRUD Operations
- SQL Queries (SELECT, INSERT, UPDATE, DELETE)
- Password Hashing (SHA256)
- Exception Handling
- File Handling (CSV Export)
- Menu Driven Interface

## 👨‍💻 Developer

- **Name:** Pawan Kumar
- **Language:** Python
- **Database:** SQLite