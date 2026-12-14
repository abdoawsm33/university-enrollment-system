class Student:
    """Store a student's basic information."""

    def __init__(self, student_id, name, email):
        self.student_id = student_id
        self.change_name(name)
        self.email = email

    def change_name(self, new_name):
        """Update the student's name if it is valid."""
        new_name = new_name.strip()
        if new_name == "":
            raise ValueError("Student name cannot be empty.")
        self.name = new_name

    def get_name(self):
        """Return the student's name."""
        return self.name

    def change_email(self, new_email):
        """Update the student's email."""
        self.email = new_email

    def matches_id(self, student_id):
        """Check whether the given ID matches."""
        return self.student_id == student_id

    def display_details(self):
        """Print the student's information."""
        print("Student ID:", self.student_id)
        print("Name:", self.get_name())
        print("Email:", self.email)
    