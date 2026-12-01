import sqlite3
import csv

# 2. Create and connect to a SQLite Database
conn = sqlite3.connect("students.db")
cursor = conn.cursor()
print("Connected to students.db")
print(type(conn), type(cursor))

# 3. Create a Table
create_table_query = """
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    course TEXT NOT NULL,
    year_level INTEGER NOT NULL
)
"""
cursor.execute(create_table_query)
conn.commit()
print("Table 'students' created successfully.")

cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
print("Tables in database:", cursor.fetchall())

# 4. Insert Sample Data into the Table
students = [
    ("Anna Reyes", "BS ECE", 3),
    ("Carlos Dela Cruz", "BS EE", 2),
    ("Mika Santos", "BS CE", 1)
]
insert_query = """
INSERT INTO students (full_name, course, year_level)
VALUES (?, ?, ?)
"""
cursor.executemany(insert_query, students)
conn.commit()
print("Sample data inserted into 'students' table.")

cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()
for row in rows:
    print(row)

# 5. Query the Data
cursor.execute("SELECT * FROM students")
print("All Students:")
for row in cursor.fetchall():
    print(row)

cursor.execute("SELECT * FROM students WHERE course = 'BS ECE'")
print("\nBS ECE Students:")
print(cursor.fetchall())

cursor.execute("SELECT * FROM students ORDER BY year_level DESC")
print("\nSorted by Year Level:")
print(cursor.fetchall())

cursor.execute("SELECT * FROM students LIMIT 2")
print("\nTop 2 Students:")
print(cursor.fetchall())

cursor.execute("SELECT * FROM students WHERE course = 'BS CE' AND year_level >= 1")
print("\nFiltered list of BS CE students:")
print(cursor.fetchall())

# 6. Update and Delete Records
cursor.execute("""
UPDATE students
SET year_level = 4
WHERE full_name = 'Anna Reyes'
""")
conn.commit()
print("Updated Anna Reyes to 4th year.")

cursor.execute("""
DELETE FROM students
WHERE full_name = 'Carlos Dela Cruz'
""")
conn.commit()
print("Deleted Carlos Dela Cruz from the database.")

cursor.execute("""
UPDATE students
SET year_level = 2
WHERE full_name = 'Mika Santos'
""")
conn.commit()
print("Mika Santos has been updated to 2nd year.")

# 7. Use Aggregate Functions
cursor.execute("SELECT COUNT(*) FROM students")
print("Total Students:", cursor.fetchone()[0])

cursor.execute("SELECT AVG(year_level) FROM students")
print("Average Year Level:", cursor.fetchone()[0])

cursor.execute("SELECT course, COUNT(*) FROM students GROUP BY course")
print("Students per Course:", cursor.fetchall())

cursor.execute("SELECT course, COUNT(*) FROM students GROUP BY course")
print("Total number of students per course:")
print(cursor.fetchall())

# 8. Close the Database Connection
cursor.close()
conn.close()
print("Database connection closed.")

# 9. Insert Data via User Input (and Try It with student details)
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

full_name = "Anonuevo, Arson Suiven T."
course = "BS ECE"
year_level = 1

cursor.execute("""
INSERT INTO students (full_name, course, year_level)
VALUES (?, ?, ?)
""", (full_name, course, year_level))
conn.commit()
print("Student record successfully added.")

cursor.execute("SELECT * FROM students")
for row in cursor.fetchall():
    print(row)

# 10. Reset Table Records for Testing
cursor.execute("DELETE FROM students")
conn.commit()
cursor.execute("DELETE FROM sqlite_sequence WHERE name='students'")
conn.commit()
print("All records deleted. ID counter reset.")

# Re-populate records for subsequent steps
cursor.executemany(insert_query, students + [(full_name, course, year_level)])
conn.commit()

# 11. Export Query Results to CSV File
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()
with open("students_export.csv", "w", newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Full Name", "Course", "Year Level"])
    writer.writerows(rows)
print("Data exported to 'students_export.csv'.")

# 12. Create and Join Tables
cursor.execute("""
CREATE TABLE IF NOT EXISTS courses (
    course_code TEXT PRIMARY KEY,
    description TEXT NOT NULL
)
""")
conn.commit()

course_data = [
    ("BS ECE", "Electronics and Communications Engineering"),
    ("BS EE", "Electrical Engineering"),
    ("BS COE", "Computer Engineering"),
    ("BS CE", "Civil Engineering")
]
cursor.executemany("""
INSERT OR IGNORE INTO courses (course_code, description)
VALUES (?, ?)
""", course_data)
conn.commit()

cursor.execute("""
SELECT s.full_name, s.course, c.description
FROM students s
JOIN courses c ON s.course = c.course_code
""")
for row in cursor.fetchall():
    print(row)

# 13. Create and Join Tables (Filtered and Sorted)
cursor.execute("""
SELECT s.full_name, s.course, c.description
FROM students s
JOIN courses c ON s.course = c.course_code
WHERE s.course = 'BS CE'
ORDER BY s.full_name ASC
""")
for row in cursor.fetchall():
    print(row)

cursor.execute("""
SELECT s.full_name, s.course, c.description
FROM students s
JOIN courses c ON s.course = c.course_code
WHERE s.course = 'BS ECE'
ORDER BY s.full_name ASC
""")
for row in cursor.fetchall():
    print(row)

# 14. Search for Records Using Pattern Matching
cursor.execute("""
SELECT * FROM students
WHERE full_name LIKE '%Reyes%'
""")
print("Static search result:")
for row in cursor.fetchall():
    print(row)

keyword = "Anonuevo"
cursor.execute("""
SELECT * FROM students
WHERE full_name LIKE ?
""", ('%' + keyword + '%',))
print("Search results:")
for row in cursor.fetchall():
    print(row)

# IV. DATA AND OBSERVATION (Snippets 1 - 20)
cursor.execute("SELECT full_name, course FROM students WHERE year_level = (SELECT MAX(year_level) FROM students)")
print("1:", cursor.fetchall())

cursor.execute("SELECT * FROM students WHERE course IN (SELECT course_code FROM courses WHERE description LIKE '%Engineering%')")
print("2:", cursor.fetchall())

cursor.execute("SELECT course, COUNT(*) AS total FROM students GROUP BY course HAVING total > 1")
print("3:", cursor.fetchall())

cursor.execute("SELECT *, CASE WHEN year_level >= 4 THEN 'Graduating' ELSE 'Regular' END AS status FROM students")
print("4:", cursor.fetchall())

cursor.execute("SELECT s.full_name, c.description FROM students s LEFT JOIN courses c ON s.course = c.course_code")
print("5:", cursor.fetchall())

cursor.execute("SELECT COUNT(*) FROM students WHERE full_name LIKE '% % %'")
print("6:", cursor.fetchone())

cursor.execute("SELECT course, MAX(year_level) FROM students GROUP BY course ORDER BY MAX(year_level) DESC")
print("7:", cursor.fetchall())

cursor.execute("SELECT * FROM students WHERE rowid % 2 = 0")
print("8:", cursor.fetchall())

cursor.execute("SELECT full_name FROM students WHERE full_name GLOB '*e*e*'")
print("9:", cursor.fetchall())

cursor.execute("SELECT full_name, course FROM students WHERE NOT EXISTS (SELECT 1 FROM courses WHERE course_code = students.course)")
print("10:", cursor.fetchall())

cursor.execute("SELECT course, COUNT(*), AVG(year_level) FROM students GROUP BY course")
print("11:", cursor.fetchall())

cursor.execute("SELECT full_name, SUBSTR(full_name, 1, 1) AS initial FROM students")
print("12:", cursor.fetchall())

cursor.execute("SELECT * FROM students WHERE full_name LIKE ? LIMIT 1", ('%' + 'Anonuevo' + '%',))
print("13:", cursor.fetchone())

cursor.execute("SELECT course, COUNT(*) FROM students GROUP BY course ORDER BY COUNT(*) DESC LIMIT 1")
print("14:", cursor.fetchall())

cursor.execute("SELECT DISTINCT course FROM students WHERE full_name LIKE '%a%' AND year_level BETWEEN 2 AND 4")
print("15:", cursor.fetchall())

cursor.execute("SELECT * FROM students WHERE LENGTH(full_name) = (SELECT MAX(LENGTH(full_name)) FROM students)")
print("16:", cursor.fetchall())

cursor.execute("SELECT COUNT(*) FROM students WHERE course = 'BS CE' AND year_level = (SELECT MIN(year_level) FROM students WHERE course = 'BS CE')")
print("17:", cursor.fetchall())

cursor.execute("SELECT s.full_name, s.year_level, c.description FROM students s JOIN courses c ON s.course = c.course_code WHERE c.description LIKE '%Computer%'")
print("18:", cursor.fetchall())

try:
    cursor.execute("SELECT * FROM unknown_table")
except Exception as e:
    print("19 Error:", e)

cursor.execute("SELECT course, COUNT(*) FROM students GROUP BY course HAVING COUNT(*) = (SELECT MAX(cnt) FROM (SELECT COUNT(*) AS cnt FROM students GROUP BY course))")
print("20:", cursor.fetchall())

cursor.close()
conn.close()

# ==========================================
# IX. APPENDICES
# ==========================================

# Appendix B: Advanced Techniques
# 2. Parameterized Queries to Prevent SQL Injection
with sqlite3.connect("students.db") as conn_adv:
    cur_adv = conn_adv.cursor()
    cur_adv.execute("INSERT INTO students (full_name, course, year_level) VALUES (?, ?, ?)", ("Test Student", "BS ECE", 1))
    conn_adv.commit()

    # 3. Transaction Management for Data Integrity
    try:
        cur_adv.execute("UPDATE students SET course = ? WHERE full_name = ?", ("BS CE", "Test Student"))
        conn_adv.commit()
    except Exception:
        conn_adv.rollback()

    # 4. Using Context Managers for Safer Code
    cur_adv.execute("SELECT * FROM students")
    print("Appendix B Context Manager Rows:", len(cur_adv.fetchall()))

    # 5. Efficient Data Retrieval with Fetch Methods
    cur_adv.execute("SELECT * FROM students")
    print("Appendix B fetchone:", cur_adv.fetchone())
    print("Appendix B fetchmany(2):", cur_adv.fetchmany(2))

    # Clean up temporary test row
    cur_adv.execute("DELETE FROM students WHERE full_name = ?", ("Test Student",))
    conn_adv.commit()

# Appendix C: Troubleshooting Tips
# 4. Use Print Statements to Inspect Data and Debug Queries
with sqlite3.connect("students.db") as conn_dbg:
    cur_dbg = conn_dbg.cursor()
    cur_dbg.execute("SELECT * FROM students")
    headers = [desc[0] for desc in cur_dbg.description]
    print("Appendix C Columns:", headers)

# Appendix E: Additional Exercises
# 1. Course Enrollment Tracker (Many-to-Many Relationship)
with sqlite3.connect("lab11_appendix.db") as conn_ex1:
    cur1 = conn_ex1.cursor()
    cur1.execute("CREATE TABLE IF NOT EXISTS ex1_students (id INTEGER PRIMARY KEY AUTOINCREMENT, full_name TEXT NOT NULL)")
    cur1.execute("CREATE TABLE IF NOT EXISTS ex1_courses (course_id INTEGER PRIMARY KEY AUTOINCREMENT, course_code TEXT UNIQUE NOT NULL, title TEXT NOT NULL)")
    cur1.execute("CREATE TABLE IF NOT EXISTS enrollments (student_id INTEGER, course_id INTEGER, UNIQUE(student_id, course_id))")

    ex1_students = [
        ("Anonuevo, Arson Suiven T.",), ("Anna Reyes",), ("Carlos Dela Cruz",), ("Mika Santos",),
        ("Liam Cruz",), ("Sofia Mendoza",), ("Noah Bautista",), ("Chloe Villanueva",),
        ("Ethan Ramos",), ("Hannah Aquino",)
    ]
    ex1_courses = [
        ("ECE 301", "Signals and Systems"),
        ("EE 201", "Circuit Analysis"),
        ("COE 302", "Microprocessors"),
        ("CE 202", "Structural Mechanics"),
        ("MATH 201", "Differential Equations")
    ]
    cur1.executemany("INSERT OR IGNORE INTO ex1_students (full_name) VALUES (?)", ex1_students)
    cur1.executemany("INSERT OR IGNORE INTO ex1_courses (course_code, title) VALUES (?, ?)", ex1_courses)

    enrollments = [
        (1, 1), (1, 3), (1, 5),
        (2, 1), (2, 2), (2, 5),
        (3, 2), (3, 5),
        (4, 4), (4, 5),
        (5, 3), (5, 5),
        (6, 1), (6, 4),
        (7, 2), (7, 3),
        (8, 1), (8, 5),
        (9, 3), (9, 4),
        (10, 2), (10, 5)
    ]
    for s_id, c_id in enrollments:
        try:
            cur1.execute("INSERT INTO enrollments (student_id, course_id) VALUES (?, ?)", (s_id, c_id))
        except sqlite3.IntegrityError:
            print(f"Warning: Duplicate enrollment for student {s_id} in course {c_id}.")
    conn_ex1.commit()

    # Duplicate attempt check
    try:
        cur1.execute("INSERT INTO enrollments (student_id, course_id) VALUES (?, ?)", (1, 1))
        conn_ex1.commit()
    except sqlite3.IntegrityError:
        print("Warning: Duplicate enrollment attempt blocked for student 1 in course 1.")

    cur1.execute("""
        SELECT s.full_name, c.course_code, c.title
        FROM enrollments e
        JOIN ex1_students s ON e.student_id = s.id
        JOIN ex1_courses c ON e.course_id = c.course_id
        WHERE s.id = ?
    """, (1,))
    print("Ex 1 Courses for Student 1:", cur1.fetchall())

    cur1.execute("""
        SELECT s.full_name, c.course_code
        FROM enrollments e
        JOIN ex1_students s ON e.student_id = s.id
        JOIN ex1_courses c ON e.course_id = c.course_id
        WHERE c.course_code = ?
    """, ("MATH 201",))
    print("Ex 1 Students in MATH 201:", cur1.fetchall())

# 2. Attendance Recording System
with sqlite3.connect("lab11_appendix.db") as conn_ex2:
    cur2 = conn_ex2.cursor()
    cur2.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            attendance_date TEXT NOT NULL,
            status TEXT CHECK(status IN ('Present', 'Absent')) NOT NULL
        )
    """)
    attendance_records = [
        (1, "2026-12-02", "Present"),
        (2, "2026-12-02", "Present"),
        (3, "2026-12-02", "Absent")
    ]
    cur2.executemany("INSERT INTO attendance (student_id, attendance_date, status) VALUES (?, ?, ?)", attendance_records)
    conn_ex2.commit()

    cur2.execute("""
        SELECT student_id, DATE(attendance_date), status
        FROM attendance
        WHERE DATE(attendance_date) = DATE(?)
    """, ("2026-12-02",))
    print("Ex 2 Attendance on 2026-12-02:", cur2.fetchall())

# 3. Profile Management with Image Upload
import os
from werkzeug.utils import secure_filename

os.makedirs("static/uploads", exist_ok=True)
with sqlite3.connect("lab11_appendix.db") as conn_ex3:
    cur3 = conn_ex3.cursor()
    cur3.execute("""
        CREATE TABLE IF NOT EXISTS user_profiles (
            user_id INTEGER PRIMARY KEY,
            display_name TEXT NOT NULL,
            image_filename TEXT
        )
    """)
    allowed_ext = {".jpg", ".jpeg", ".png"}
    raw_filename = "profile pic.png"
    ext = os.path.splitext(raw_filename)[1].lower()
    if ext in allowed_ext:
        safe_name = secure_filename(raw_filename)
        upload_path = os.path.join("static", "uploads", safe_name)
        with open(upload_path, "wb") as img_file:
            img_file.write(b"")
        current_user_id = 1079
        display_name = "Anonuevo, Arson Suiven T."
        cur3.execute("""
            INSERT INTO user_profiles (user_id, display_name, image_filename)
            VALUES (?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                display_name = excluded.display_name,
                image_filename = excluded.image_filename
        """, (current_user_id, display_name, safe_name))
        conn_ex3.commit()
        cur3.execute("SELECT display_name, image_filename FROM user_profiles WHERE user_id = ?", (current_user_id,))
        profile = cur3.fetchone()
        print("Ex 3 Dashboard:", profile, f'<img src="{{{{ url_for(\'static\', filename=\'uploads/\' + user.image_filename) }}}}">')
