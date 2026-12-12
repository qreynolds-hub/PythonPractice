CPSC 3310 College Registration System
=====================================

Run from this project folder:
    python registration_client.py

Expected project structure:
    data/students.dat
    data/courses.dat
    skeleton/                 (original professor starter files)
    student.py
    course.py
    enrollment.py
    data_loader.py
    registration_database.py
    registration_client.py
    registration.db           (created automatically)

The client menu follows the professor's supplied skeleton:
1 Enroll a Student in a Course
2 View All Students
3 View All Courses
4 View All Enrollments
5 View All Students in a Course
6 View All Courses for a Student
7 Exit

The database uses primary keys, foreign keys, a unique student/course
enrollment pair, parameterized SQL, JOIN queries, and transaction handling.
The .dat files are Python pickle files and are loaded from the data folder.
