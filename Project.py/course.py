class Course:
    """A course record."""

    def __init__(self, course_id, title, department, credits):
        self.course_id = int(course_id)
        self.title = str(title)
        self.department = str(department)
        self.credits = int(credits)

    def __str__(self):
        return (f"{self.course_id:<10} {self.title:<48} "
                f"{self.department:<25} {self.credits}")
