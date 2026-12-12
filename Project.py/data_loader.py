import pickle

from student import Student
from course import Course


class DataLoader:
    """Loads pickled student and course records into the database."""

    def __init__(self, db):
        self.__db = db

    def load_students(self, file_path):
        inserted_count = 0
        updated_count = 0
        try:
            with open(file_path, "rb") as data_file:
                records = pickle.load(data_file)

            for student_id, name, major in records:
                student = Student(student_id, name, major)
                if self.__db.student_exists(student_id):
                    self.__db.update_student(student)
                    updated_count += 1
                else:
                    self.__db.add_student(student)
                    inserted_count += 1

            self.__db.commit()
            return inserted_count, updated_count
        except Exception:
            self.__db.rollback()
            raise

    def load_courses(self, file_path):
        inserted_count = 0
        updated_count = 0
        try:
            with open(file_path, "rb") as data_file:
                records = pickle.load(data_file)

            for course_id, title, department, credits in records:
                course = Course(course_id, title, department, credits)
                if self.__db.course_exists(course_id):
                    self.__db.update_course(course)
                    updated_count += 1
                else:
                    self.__db.add_course(course)
                    inserted_count += 1

            self.__db.commit()
            return inserted_count, updated_count
        except Exception:
            self.__db.rollback()
            raise
