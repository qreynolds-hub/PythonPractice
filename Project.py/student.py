class Student:
    """A student record."""

    def __init__(self, student_id, name, major):
        self.student_id = int(student_id)
        self.name = str(name)
        self.major = str(major)

    def __str__(self):
        return f"{self.student_id:<10} {self.name:<25} {self.major}"
