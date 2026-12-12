class Enrollment:
    """Connects one student with one course."""

    def __init__(self, student_id, course_id):
        self.student_id = int(student_id)
        self.course_id = int(course_id)
