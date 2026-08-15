-- ==============================================
-- Campus Connect - Database Schema (SQLite / MySQL compatible)
-- ==============================================

DROP TABLE IF EXISTS marks;
DROP TABLE IF EXISTS attendance;
DROP TABLE IF EXISTS students;
DROP TABLE IF EXISTS courses;
DROP TABLE IF EXISTS admins;

CREATE TABLE admins (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    full_name TEXT NOT NULL
);

CREATE TABLE courses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_name TEXT NOT NULL,
    course_code TEXT UNIQUE NOT NULL,
    duration_years INTEGER NOT NULL,
    total_seats INTEGER NOT NULL DEFAULT 60
);

CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    roll_no TEXT UNIQUE NOT NULL,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    phone TEXT,
    dob TEXT,
    address TEXT,
    course_id INTEGER,
    year_of_study INTEGER DEFAULT 1,
    admission_date TEXT DEFAULT (date('now')),
    FOREIGN KEY (course_id) REFERENCES courses(id)
);

CREATE TABLE attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    subject TEXT NOT NULL,
    att_date TEXT NOT NULL,
    status TEXT NOT NULL CHECK(status IN ('Present','Absent')),
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
);

CREATE TABLE marks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    subject TEXT NOT NULL,
    exam_type TEXT NOT NULL,
    marks_obtained REAL NOT NULL,
    max_marks REAL NOT NULL DEFAULT 100,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
);

-- ================= Sample / Seed Data =================

INSERT INTO admins (username, password, full_name) VALUES
('admin', 'admin123', 'System Administrator');

INSERT INTO courses (course_name, course_code, duration_years, total_seats) VALUES
('Computer Science Engineering', 'CSE', 4, 60),
('Information Technology', 'IT', 4, 60),
('Business Administration', 'BBA', 3, 50),
('Electronics & Communication', 'ECE', 4, 60);

INSERT INTO students (roll_no, name, email, password, phone, dob, address, course_id, year_of_study) VALUES
('CSE2023001', 'Rohan Sharma', 'rohan.sharma@campus.edu', 'student123', '9876543210', '2004-05-12', 'Bhopal, MP', 1, 2),
('CSE2023002', 'Priya Verma', 'priya.verma@campus.edu', 'student123', '9876543211', '2004-08-23', 'Indore, MP', 1, 2),
('IT2023001', 'Aman Gupta', 'aman.gupta@campus.edu', 'student123', '9876543212', '2003-11-02', 'Pachmarhi, MP', 2, 2),
('BBA2023001', 'Sneha Rathore', 'sneha.rathore@campus.edu', 'student123', '9876543213', '2004-01-15', 'Jabalpur, MP', 3, 1);

INSERT INTO attendance (student_id, subject, att_date, status) VALUES
(1, 'Data Structures', '2026-08-01', 'Present'),
(1, 'Data Structures', '2026-08-02', 'Absent'),
(1, 'DBMS', '2026-08-01', 'Present'),
(2, 'Data Structures', '2026-08-01', 'Present'),
(2, 'DBMS', '2026-08-01', 'Present');

INSERT INTO marks (student_id, subject, exam_type, marks_obtained, max_marks) VALUES
(1, 'Data Structures', 'Mid-Term', 78, 100),
(1, 'DBMS', 'Mid-Term', 85, 100),
(2, 'Data Structures', 'Mid-Term', 91, 100),
(2, 'DBMS', 'Mid-Term', 88, 100);
