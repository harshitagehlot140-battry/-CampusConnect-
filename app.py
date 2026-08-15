"""
Campus Connect - College Management & Student Portal
Mini Project | Python (Flask) + SQL (SQLite) + HTML/CSS

Run:
    python init_db.py     -> creates and seeds the database (run once)
    python app.py         -> starts the web server
    open http://127.0.0.1:5000
"""

from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
from datetime import date

app = Flask(__name__)
app.secret_key = "campus_connect_secret_key_2026"
DB_NAME = "campus.db"


# ---------------------------------------------------------
# Database helper
# ---------------------------------------------------------
def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


# ---------------------------------------------------------
# Home
# ---------------------------------------------------------
@app.route("/")
def home():
    return render_template("index.html")


# ---------------------------------------------------------
# ADMIN AUTH
# ---------------------------------------------------------
@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"].strip()
        db = get_db()
        admin = db.execute(
            "SELECT * FROM admins WHERE username=? AND password=?",
            (username, password)
        ).fetchone()
        db.close()
        if admin:
            session["admin_id"] = admin["id"]
            session["admin_name"] = admin["full_name"]
            return redirect(url_for("admin_dashboard"))
        flash("Invalid admin credentials!", "error")
    return render_template("admin_login.html")


@app.route("/admin/logout")
def admin_logout():
    session.pop("admin_id", None)
    session.pop("admin_name", None)
    return redirect(url_for("home"))


def admin_required():
    return "admin_id" in session


# ---------------------------------------------------------
# STUDENT AUTH
# ---------------------------------------------------------
@app.route("/student/login", methods=["GET", "POST"])
def student_login():
    if request.method == "POST":
        email = request.form["email"].strip()
        password = request.form["password"].strip()
        db = get_db()
        student = db.execute(
            "SELECT * FROM students WHERE email=? AND password=?",
            (email, password)
        ).fetchone()
        db.close()
        if student:
            session["student_id"] = student["id"]
            session["student_name"] = student["name"]
            return redirect(url_for("student_dashboard"))
        flash("Invalid student credentials!", "error")
    return render_template("student_login.html")


@app.route("/student/logout")
def student_logout():
    session.pop("student_id", None)
    session.pop("student_name", None)
    return redirect(url_for("home"))


def student_required():
    return "student_id" in session


# ---------------------------------------------------------
# ADMIN DASHBOARD
# ---------------------------------------------------------
@app.route("/admin/dashboard")
def admin_dashboard():
    if not admin_required():
        return redirect(url_for("admin_login"))
    db = get_db()
    total_students = db.execute("SELECT COUNT(*) c FROM students").fetchone()["c"]
    total_courses = db.execute("SELECT COUNT(*) c FROM courses").fetchone()["c"]
    total_attendance = db.execute("SELECT COUNT(*) c FROM attendance").fetchone()["c"]
    recent_students = db.execute(
        "SELECT s.*, c.course_name FROM students s LEFT JOIN courses c ON s.course_id=c.id "
        "ORDER BY s.id DESC LIMIT 5"
    ).fetchall()
    db.close()
    return render_template(
        "admin_dashboard.html",
        total_students=total_students,
        total_courses=total_courses,
        total_attendance=total_attendance,
        recent_students=recent_students,
    )


# ---------------------------------------------------------
# MANAGE STUDENTS (CRUD)
# ---------------------------------------------------------
@app.route("/admin/students")
def manage_students():
    if not admin_required():
        return redirect(url_for("admin_login"))
    db = get_db()
    students = db.execute(
        "SELECT s.*, c.course_name FROM students s LEFT JOIN courses c ON s.course_id=c.id ORDER BY s.id"
    ).fetchall()
    db.close()
    return render_template("manage_students.html", students=students)


@app.route("/admin/students/add", methods=["GET", "POST"])
def add_student():
    if not admin_required():
        return redirect(url_for("admin_login"))
    db = get_db()
    courses = db.execute("SELECT * FROM courses").fetchall()

    if request.method == "POST":
        try:
            db.execute(
                """INSERT INTO students
                   (roll_no, name, email, password, phone, dob, address, course_id, year_of_study)
                   VALUES (?,?,?,?,?,?,?,?,?)""",
                (
                    request.form["roll_no"].strip(),
                    request.form["name"].strip(),
                    request.form["email"].strip(),
                    request.form["password"].strip(),
                    request.form["phone"].strip(),
                    request.form["dob"],
                    request.form["address"].strip(),
                    request.form["course_id"],
                    request.form["year_of_study"],
                ),
            )
            db.commit()
            flash("Student added successfully!", "success")
            db.close()
            return redirect(url_for("manage_students"))
        except sqlite3.IntegrityError:
            flash("Roll No / Email already exists!", "error")

    db.close()
    return render_template("add_student.html", courses=courses)


@app.route("/admin/students/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):
    if not admin_required():
        return redirect(url_for("admin_login"))
    db = get_db()
    courses = db.execute("SELECT * FROM courses").fetchall()

    if request.method == "POST":
        db.execute(
            """UPDATE students SET name=?, email=?, phone=?, dob=?, address=?,
               course_id=?, year_of_study=? WHERE id=?""",
            (
                request.form["name"].strip(),
                request.form["email"].strip(),
                request.form["phone"].strip(),
                request.form["dob"],
                request.form["address"].strip(),
                request.form["course_id"],
                request.form["year_of_study"],
                student_id,
            ),
        )
        db.commit()
        db.close()
        flash("Student updated successfully!", "success")
        return redirect(url_for("manage_students"))

    student = db.execute("SELECT * FROM students WHERE id=?", (student_id,)).fetchone()
    db.close()
    return render_template("edit_student.html", student=student, courses=courses)


@app.route("/admin/students/delete/<int:student_id>")
def delete_student(student_id):
    if not admin_required():
        return redirect(url_for("admin_login"))
    db = get_db()
    db.execute("DELETE FROM students WHERE id=?", (student_id,))
    db.commit()
    db.close()
    flash("Student deleted.", "success")
    return redirect(url_for("manage_students"))


# ---------------------------------------------------------
# MANAGE COURSES
# ---------------------------------------------------------
@app.route("/admin/courses")
def manage_courses():
    if not admin_required():
        return redirect(url_for("admin_login"))
    db = get_db()
    courses = db.execute(
        "SELECT c.*, (SELECT COUNT(*) FROM students s WHERE s.course_id=c.id) as enrolled FROM courses c"
    ).fetchall()
    db.close()
    return render_template("manage_courses.html", courses=courses)


@app.route("/admin/courses/add", methods=["GET", "POST"])
def add_course():
    if not admin_required():
        return redirect(url_for("admin_login"))
    if request.method == "POST":
        db = get_db()
        try:
            db.execute(
                "INSERT INTO courses (course_name, course_code, duration_years, total_seats) VALUES (?,?,?,?)",
                (
                    request.form["course_name"].strip(),
                    request.form["course_code"].strip().upper(),
                    request.form["duration_years"],
                    request.form["total_seats"],
                ),
            )
            db.commit()
            flash("Course added successfully!", "success")
        except sqlite3.IntegrityError:
            flash("Course code already exists!", "error")
        db.close()
        return redirect(url_for("manage_courses"))
    return render_template("add_course.html")


@app.route("/admin/courses/delete/<int:course_id>")
def delete_course(course_id):
    if not admin_required():
        return redirect(url_for("admin_login"))
    db = get_db()
    db.execute("DELETE FROM courses WHERE id=?", (course_id,))
    db.commit()
    db.close()
    flash("Course deleted.", "success")
    return redirect(url_for("manage_courses"))


# ---------------------------------------------------------
# ATTENDANCE (Admin marks it)
# ---------------------------------------------------------
@app.route("/admin/attendance", methods=["GET", "POST"])
def mark_attendance():
    if not admin_required():
        return redirect(url_for("admin_login"))
    db = get_db()
    students = db.execute("SELECT * FROM students ORDER BY name").fetchall()

    if request.method == "POST":
        student_id = request.form["student_id"]
        subject = request.form["subject"].strip()
        att_date = request.form["att_date"]
        status = request.form["status"]
        db.execute(
            "INSERT INTO attendance (student_id, subject, att_date, status) VALUES (?,?,?,?)",
            (student_id, subject, att_date, status),
        )
        db.commit()
        flash("Attendance recorded!", "success")

    records = db.execute(
        """SELECT a.*, s.name, s.roll_no FROM attendance a
           JOIN students s ON a.student_id = s.id
           ORDER BY a.id DESC LIMIT 15"""
    ).fetchall()
    db.close()
    return render_template(
        "mark_attendance.html", students=students, records=records, today=date.today().isoformat()
    )


# ---------------------------------------------------------
# MARKS (Admin adds it)
# ---------------------------------------------------------
@app.route("/admin/marks", methods=["GET", "POST"])
def add_marks():
    if not admin_required():
        return redirect(url_for("admin_login"))
    db = get_db()
    students = db.execute("SELECT * FROM students ORDER BY name").fetchall()

    if request.method == "POST":
        db.execute(
            """INSERT INTO marks (student_id, subject, exam_type, marks_obtained, max_marks)
               VALUES (?,?,?,?,?)""",
            (
                request.form["student_id"],
                request.form["subject"].strip(),
                request.form["exam_type"].strip(),
                request.form["marks_obtained"],
                request.form["max_marks"],
            ),
        )
        db.commit()
        flash("Marks added!", "success")

    records = db.execute(
        """SELECT m.*, s.name, s.roll_no FROM marks m
           JOIN students s ON m.student_id = s.id
           ORDER BY m.id DESC LIMIT 15"""
    ).fetchall()
    db.close()
    return render_template("add_marks.html", students=students, records=records)


# ---------------------------------------------------------
# STUDENT DASHBOARD / PORTAL
# ---------------------------------------------------------
@app.route("/student/dashboard")
def student_dashboard():
    if not student_required():
        return redirect(url_for("student_login"))
    db = get_db()
    student = db.execute(
        "SELECT s.*, c.course_name FROM students s LEFT JOIN courses c ON s.course_id=c.id WHERE s.id=?",
        (session["student_id"],),
    ).fetchone()

    total_classes = db.execute(
        "SELECT COUNT(*) c FROM attendance WHERE student_id=?", (session["student_id"],)
    ).fetchone()["c"]
    present_classes = db.execute(
        "SELECT COUNT(*) c FROM attendance WHERE student_id=? AND status='Present'",
        (session["student_id"],),
    ).fetchone()["c"]
    attendance_pct = round((present_classes / total_classes) * 100, 1) if total_classes else 0

    marks = db.execute(
        "SELECT * FROM marks WHERE student_id=?", (session["student_id"],)
    ).fetchall()
    db.close()
    return render_template(
        "student_dashboard.html",
        student=student,
        attendance_pct=attendance_pct,
        total_classes=total_classes,
        present_classes=present_classes,
        marks=marks,
    )


@app.route("/student/attendance")
def view_attendance():
    if not student_required():
        return redirect(url_for("student_login"))
    db = get_db()
    records = db.execute(
        "SELECT * FROM attendance WHERE student_id=? ORDER BY att_date DESC",
        (session["student_id"],),
    ).fetchall()
    db.close()
    return render_template("view_attendance.html", records=records)


@app.route("/student/marks")
def view_marks():
    if not student_required():
        return redirect(url_for("student_login"))
    db = get_db()
    records = db.execute(
        "SELECT * FROM marks WHERE student_id=? ORDER BY id DESC", (session["student_id"],)
    ).fetchall()
    db.close()
    return render_template("view_marks.html", records=records)


@app.route("/student/profile", methods=["GET", "POST"])
def student_profile():
    if not student_required():
        return redirect(url_for("student_login"))
    db = get_db()
    if request.method == "POST":
        db.execute(
            "UPDATE students SET phone=?, address=? WHERE id=?",
            (request.form["phone"].strip(), request.form["address"].strip(), session["student_id"]),
        )
        db.commit()
        flash("Profile updated!", "success")

    student = db.execute(
        "SELECT s.*, c.course_name FROM students s LEFT JOIN courses c ON s.course_id=c.id WHERE s.id=?",
        (session["student_id"],),
    ).fetchone()
    db.close()
    return render_template("student_profile.html", student=student)


# ---------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
