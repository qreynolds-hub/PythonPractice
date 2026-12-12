import sqlite3

from student import Student
from course import Course


class RegistrationDatabase:
    """Handles all SQLite operations for the College Registration System."""

    def __init__(self, db_name='registration.db'):
        self.__conn = sqlite3.connect(db_name)
        self.__conn.execute('PRAGMA foreign_keys = ON')
        self.__cur = self.__conn.cursor()
        self.__create_tables()

    def __create_tables(self):
        self.__cur.execute("""
            CREATE TABLE IF NOT EXISTS Students (
                StudentID INTEGER PRIMARY KEY,
                Name TEXT NOT NULL,
                Major TEXT NOT NULL
            )
        """)
        self.__cur.execute("""
            CREATE TABLE IF NOT EXISTS Courses (
                CourseID INTEGER PRIMARY KEY,
                Title TEXT NOT NULL,
                Department TEXT NOT NULL,
                Credits INTEGER NOT NULL CHECK (Credits > 0)
            )
        """)
        self.__cur.execute("""
            CREATE TABLE IF NOT EXISTS Enrollments (
                EnrollmentID INTEGER PRIMARY KEY AUTOINCREMENT,
                StudentID INTEGER NOT NULL,
                CourseID INTEGER NOT NULL,
                UNIQUE (StudentID, CourseID),
                FOREIGN KEY (StudentID) REFERENCES Students(StudentID)
                    ON DELETE CASCADE,
                FOREIGN KEY (CourseID) REFERENCES Courses(CourseID)
                    ON DELETE CASCADE
            )
        """)
        self.__conn.commit()

    # ---------------- Students ----------------

    def add_student(self, student):
        self.__cur.execute(
            "INSERT INTO Students (StudentID, Name, Major) VALUES (?, ?, ?)",
            (student.student_id, student.name, student.major)
        )

    def update_student(self, student):
        self.__cur.execute(
            "UPDATE Students SET Name = ?, Major = ? WHERE StudentID = ?",
            (student.name, student.major, student.student_id)
        )
        return self.__cur.rowcount > 0

    def student_exists(self, student_id):
        self.__cur.execute(
            "SELECT 1 FROM Students WHERE StudentID = ?", (student_id,)
        )
        return self.__cur.fetchone() is not None

    def get_all_students(self):
        self.__cur.execute(
            "SELECT StudentID, Name, Major FROM Students ORDER BY StudentID"
        )
        return [Student(*row) for row in self.__cur.fetchall()]

    # ---------------- Courses ----------------

    def add_course(self, course):
        self.__cur.execute(
            """INSERT INTO Courses (CourseID, Title, Department, Credits)
               VALUES (?, ?, ?, ?)""",
            (course.course_id, course.title, course.department, course.credits)
        )

    def update_course(self, course):
        self.__cur.execute(
            """UPDATE Courses SET Title = ?, Department = ?, Credits = ?
               WHERE CourseID = ?""",
            (course.title, course.department, course.credits, course.course_id)
        )
        return self.__cur.rowcount > 0

    def course_exists(self, course_id):
        self.__cur.execute(
            "SELECT 1 FROM Courses WHERE CourseID = ?", (course_id,)
        )
        return self.__cur.fetchone() is not None

    def get_all_courses(self):
        self.__cur.execute(
            """SELECT CourseID, Title, Department, Credits
               FROM Courses ORDER BY CourseID"""
        )
        return [Course(*row) for row in self.__cur.fetchall()]

    # ---------------- Enrollments ----------------

    def add_enrollment(self, enrollment):
        self.__cur.execute(
            "INSERT INTO Enrollments (StudentID, CourseID) VALUES (?, ?)",
            (enrollment.student_id, enrollment.course_id)
        )
        self.__conn.commit()

    def get_all_enrollments(self):
        self.__cur.execute("""
            SELECT Students.Name, Courses.Title
            FROM Enrollments
            INNER JOIN Students ON Enrollments.StudentID = Students.StudentID
            INNER JOIN Courses ON Enrollments.CourseID = Courses.CourseID
            ORDER BY Students.Name, Courses.Title
        """)
        return self.__cur.fetchall()

    def get_students_in_course(self, course_id):
        self.__cur.execute(
            "SELECT Title FROM Courses WHERE CourseID = ?", (course_id,)
        )
        row = self.__cur.fetchone()
        if row is None:
            return (None, [])
        title = row[0]
        self.__cur.execute("""
            SELECT Students.Name
            FROM Enrollments
            INNER JOIN Students ON Enrollments.StudentID = Students.StudentID
            WHERE Enrollments.CourseID = ?
            ORDER BY Students.Name
        """, (course_id,))
        return (title, [r[0] for r in self.__cur.fetchall()])

    def get_courses_for_student(self, student_id):
        self.__cur.execute(
            "SELECT Name FROM Students WHERE StudentID = ?", (student_id,)
        )
        row = self.__cur.fetchone()
        if row is None:
            return (None, [])
        name = row[0]
        self.__cur.execute("""
            SELECT Courses.Title
            FROM Enrollments
            INNER JOIN Courses ON Enrollments.CourseID = Courses.CourseID
            WHERE Enrollments.StudentID = ?
            ORDER BY Courses.Title
        """, (student_id,))
        return (name, [r[0] for r in self.__cur.fetchall()])

    # ---------------- Transaction control ----------------

    def commit(self):
        self.__conn.commit()

    def rollback(self):
        self.__conn.rollback()

    def close(self):
        self.__conn.close()
