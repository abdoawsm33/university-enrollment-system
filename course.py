class Course:
    """Store course details and the assigned instructor."""

    def __init__(self, course_id, name, instructor):
        self.course_id = course_id
        self.name = name
        self.instructor = instructor

    def change_name(self, new_name):
        """Update the course name."""
        self.name = new_name

    def assign_instructor(self, instructor):
        """Assign an instructor to the course."""
        self.instructor = instructor

    def matches_id(self, course_id):
        """Check whether the given ID matches."""
        return self.course_id == course_id

    def display_details(self):
        """Print the course details."""
        print("Course ID:", self.course_id)
        print("Course name:", self.name)
        print("Instructor:", self.instructor.name)

