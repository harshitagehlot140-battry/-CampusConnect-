# 🎓 Campus Connect — College Management & Student Portal

A mini project built with **Python (Flask)**, **SQL (SQLite)**, and **HTML/CSS**.

Two portals in one app:
- **Admin Portal** – manage students, courses, attendance, and exam marks.
- **Student Portal** – view profile, attendance %, and marks.

---

## 🧰 Tech Stack

| Layer      | Technology              |
|------------|--------------------------|
| Backend    | Python 3 + Flask         |
| Database   | SQLite (SQL)             |
| Frontend   | HTML5 + CSS3 (Jinja2 templates) |
| Sessions   | Flask `session` (cookie-based login) |

---

## 📁 Project Structure

```
campus_connect/
│
├── app.py                 # Main Flask application (all routes)
├── init_db.py              # Script to create & seed the SQLite database
├── schema.sql               # SQL schema + seed data
├── requirements.txt
├── README.md
│
├── templates/               # HTML (Jinja2) templates
│   ├── base.html
│   ├── index.html
│   ├── admin_login.html
│   ├── student_login.html
│   ├── admin_dashboard.html
│   ├── manage_students.html
│   ├── add_student.html
│   ├── edit_student.html
│   ├── manage_courses.html
│   ├── add_course.html
│   ├── mark_attendance.html
│   ├── add_marks.html
│   ├── student_dashboard.html
│   ├── view_attendance.html
│   ├── view_marks.html
│   └── student_profile.html
│
└── static/
    └── css/
        └── style.css        # All styling
```

---

## ⚙️ Setup & Run Instructions

### 1. Install Python (3.8+) if not already installed
Check with: `python --version`

### 2. (Recommended) Create a virtual environment
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Initialize the database
This creates `campus.db` (SQLite) using `schema.sql` and adds demo data.
```bash
python init_db.py
```

### 5. Run the app
```bash
python app.py
```

### 6. Open in browser
```
http://127.0.0.1:5000
```

---

## 🔑 Demo Login Credentials

**Admin Portal**
- Username: `admin`
- Password: `admin123`

**Student Portal**
- Email: `rohan.sharma@campus.edu`
- Password: `student123`

(A few more demo students are seeded — see `schema.sql`.)

---

## ✨ Features

### Admin
- Dashboard with live stats (students, courses, attendance records)
- Add / Edit / Delete students
- Add / Delete courses (with seat tracking)
- Mark attendance (subject + date + status)
- Add exam marks per student/subject

### Student
- Personal dashboard with attendance % and progress bar
- View full attendance history
- View marks with auto-calculated percentage & grade
- Update phone/address in profile

---

## 🗄️ Database Design (SQL)

- `admins (id, username, password, full_name)`
- `courses (id, course_name, course_code, duration_years, total_seats)`
- `students (id, roll_no, name, email, password, phone, dob, address, course_id, year_of_study, admission_date)`
- `attendance (id, student_id, subject, att_date, status)`
- `marks (id, student_id, subject, exam_type, marks_obtained, max_marks)`

Relationships: `students.course_id → courses.id`, `attendance.student_id → students.id`, `marks.student_id → students.id`.

---

## 📝 Notes for Submission / Viva

- Passwords are stored as **plain text** for simplicity (mini-project scope). For production, use `werkzeug.security.generate_password_hash`.
- Database is SQLite — file-based, no server setup needed, easy to demo.
- To reset all data, just re-run `python init_db.py`.
- Built using Flask's MVC-like pattern: `app.py` (controller/routes) + `templates/` (view) + `schema.sql`/`campus.db` (model/data).

---

## 🚀 Possible Extensions
- Password hashing & "forgot password" flow
- Fee management module
- Timetable & notice board
- Export attendance/marks to PDF/Excel
- Email notifications
