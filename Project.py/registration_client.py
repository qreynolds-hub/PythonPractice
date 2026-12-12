import sqlite3
import pickle
from pathlib import Path

from registration_database import RegistrationDatabase
from data_loader import DataLoader
from enrollment import Enrollment

BASE_DIR = Path(__file__).resolve().parent
DATABASE_NAME = str(BASE_DIR / 'registration.db')
STUDENTS_FILE = str(BASE_DIR / 'data' / 'students.dat')
COURSES_FILE = str(BASE_DIR / 'data' / 'courses.dat')


def main():
    db = RegistrationDatabase(DATABASE_NAME)
    loader = DataLoader(db)

    load_students(loader, db)
    load_courses(loader, db)

    try:
        while True:
            display_menu()
            choice = read_int("Enter your choice: ")

            if choice is None:
                print("Please enter a valid whole number.")
                continue
            if choice == 1:
                enroll_student(db)
            elif choice == 2:
                view_all_students(db)
            elif choice == 3:
                view_all_courses(db)
            elif choice == 4:
                view_all_enrollments(db)
            elif choice == 5:
                view_students_in_course(db)
            elif choice == 6:
                view_courses_for_student(db)
            elif choice == 7:
                print("Exiting College Registration System.")
                break
            else:
                print("Invalid choice. Select a number from 1 to 7.")
    finally:
        db.close()


def display_menu():
    print("""
========== College Registration System ==========
1. Enroll a Student in a Course
2. View All Students
3. View All Courses
4. View All Enrollments
5. View All Students in a Course
6. View All Courses for a Student
7. Exit
""")


def read_int(prompt):
    try:
        return int(input(prompt))
    except (ValueError, TypeError):
        return None


def load_students(loader, db):
    try:
        inserted, updated = loader.load_students(STUDENTS_FILE)
        print(f"Students: {inserted} inserted, {updated} updated.")
    except (OSError, pickle.UnpicklingError, EOFError, ValueError,
            sqlite3.Error) as error:
        db.rollback()
        print(f"Could not load students: {error}")


def load_courses(loader, db):
    try:
        inserted, updated = loader.load_courses(COURSES_FILE)
        print(f"Courses: {inserted} inserted, {updated} updated.")
    except (OSError, pickle.UnpicklingError, EOFError, ValueError,
            sqlite3.Error) as error:
        db.rollback()
        print(f"Could not load courses: {error}")


def enroll_student(db):
    print("\n--- Students ---")
    view_all_students(db)
    print("\n--- Courses ---")
    view_all_courses(db)

    student_id = read_int("Enter StudentID: ")
    if student_id is None:
        print("Invalid StudentID.")
        return
    course_id = read_int("Enter CourseID: ")
    if course_id is None:
        print("Invalid CourseID.")
        return

    if not db.student_exists(student_id):
        print(f"Student {student_id} does not exist.")
        return
    if not db.course_exists(course_id):
        print(f"Course {course_id} does not exist.")
        return

    try:
        db.add_enrollment(Enrollment(student_id, course_id))
        print("Enrollment successful. Transaction committed.")
    except sqlite3.IntegrityError as error:
        db.rollback()
        print(f"Enrollment could not be added: {error}")
    except sqlite3.Error as error:
        db.rollback()
        print(f"Database error. Transaction rolled back: {error}")


def view_all_students(db):
    print("\n--- Students ---")
    students = db.get_all_students()
    if not students:
        print("No students found.")
        return
    print(f"{'StudentID':<10} {'Name':<25} Major")
    print("-" * 65)
    for student in students:
        print(student)


def view_all_courses(db):
    print("\n--- Courses ---")
    courses = db.get_all_courses()
    if not courses:
        print("No courses found.")
        return
    print(f"{'CourseID':<10} {'Title':<48} {'Department':<25} Credits")
    print("-" * 100)
    for course in courses:
        print(course)


def view_all_enrollments(db):
    print("\n--- Enrollments ---")
    enrollments = db.get_all_enrollments()
    if not enrollments:
        print("No enrollments found.")
        return
    for student_name, course_title in enrollments:
        print(f"Student: {student_name}   Course: {course_title}")


def view_students_in_course(db):
    view_all_courses(db)
    course_id = read_int("Enter CourseID: ")
    if course_id is None:
        print("Invalid CourseID.")
        return
    title, students = db.get_students_in_course(course_id)
    if title is None:
        print("Course not found.")
        return
    print(f"Students enrolled in {title}:")
    if not students:
        print("No students are enrolled in this course.")
    else:
        for name in students:
            print(name)


def view_courses_for_student(db):
    view_all_students(db)
    student_id = read_int("Enter StudentID: ")
    if student_id is None:
        print("Invalid StudentID.")
        return
    name, courses = db.get_courses_for_student(student_id)
    if name is None:
        print("Student not found.")
        return
    print(f"Courses for {name}:")
    if not courses:
        print("This student is not enrolled in any courses.")
    else:
        for title in courses:
            print(title)


if __name__ == '__main__':
    main()
