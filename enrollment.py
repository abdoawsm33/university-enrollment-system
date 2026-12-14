class Enrollment:
    """Store a student's enrollment information."""
    def __init__(self, student, course):
        self.student = student
        self.course = course
        self.grade = None

    def set_grade(self, grade):
        """"record a grade from 0 to 100"""
        if grade < 0 or grade > 100:
            raise ValueError("Grade must be between 0 and 100")
        self.grade = grade

    def matches_student(self, student_id):
        """Check whether the Enrollment belongs to the given student."""
        return self.student.matches_id(student_id)

    def matches_course(self, course_id):
        """Check whether the enrollment belongs to this course."""
        return self.course.matches_id(course_id)

    def display_details(self):
        """Print the enrollment information."""
        print("Student:", self.student.name)
        print("Course:", self.course.name)

        if self.grade is None:
            print("Grade is no recorded Yet")
        else :
            print("Grade:", self.grade)
    