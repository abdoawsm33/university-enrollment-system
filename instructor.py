class Instructor:
    """Store an instructor's basic information."""

    def __init__(self, instructor_id, name, email, department):
        self.instructor_id = instructor_id
        self.name = name
        self.email = email
        self.department = department

    def change_department(self, new_department):
        """Update the instructor's department."""
        self.department = new_department

    def change_email(self, new_email):
        """Update the instructor's email."""
        self.email = new_email

    def matches_id(self, instructor_id):
        """Check whether the given ID matches."""
        return self.instructor_id == instructor_id

    def display_details(self):
        """Print the instructor's details."""
        print("Instructor ID:", self.instructor_id)
        print("Name:", self.name)
        print("Email:", self.email)
        print("Department:", self.department)

