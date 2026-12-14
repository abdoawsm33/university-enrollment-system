from course import Course
from enrollment import Enrollment
from instructor import Instructor
from student import Student

students = []

instructors = []

courses = []

enrollments = []

try:
    with open("students.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()

    for index in range(0, len(lines) - 2, 3):
        student_id = lines[index].rstrip("\n")
        name = lines[index + 1].rstrip("\n")
        email = lines[index + 2].rstrip("\n")

        student = Student(student_id, name, email)
        students.append(student)

except FileNotFoundError:
    # On the first run, there may be no saved students yet.
    pass

try:
    with open("instructors.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()

    for index in range(0, len(lines) - 3, 4):
        instructor_id = lines[index].rstrip("\n")
        instructor_name = lines[index + 1].rstrip("\n")
        instructor_email = lines[index + 2].rstrip("\n")
        department = lines[index + 3].rstrip("\n")

        instructor = Instructor(
            instructor_id, instructor_name, instructor_email, department
        )
        instructors.append(instructor)

except FileNotFoundError:
    # There is no instructor file until the first instructor is saved.
    pass


try:
    with open("courses.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()

    for index in range(0, len(lines) - 2, 3):
        course_id = lines[index].rstrip("\n")
        course_name = lines[index + 1].rstrip("\n")
        instructor_id = lines[index + 2].rstrip("\n")

        for instructor in instructors:
            if instructor.matches_id(instructor_id):
                course = Course(course_id, course_name, instructor)
                courses.append(course)
                break

except FileNotFoundError:
    # The file is created when the first course is saved.
    pass

try:
    with open("enrollments.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()

    for index in range(0, len(lines) - 2, 3):
        student_id = lines[index].rstrip("\n")
        course_id = lines[index + 1].rstrip("\n")
        saved_grade = lines[index + 2].rstrip("\n")

        selected_student = None
        for student in students:
            if student.matches_id(student_id):
                selected_student = student
                break

        selected_course = None
        for course in courses:
            if course.matches_id(course_id):
                selected_course = course
                break

        if selected_student is None or selected_course is None:
            print("Skipped an enrollment with a missing student or course.")
            continue

        enrollment = Enrollment(selected_student, selected_course)
        if saved_grade != "":
            enrollment.set_grade(int(saved_grade))
        enrollments.append(enrollment)

except FileNotFoundError:
    # The file is created when the program exits for the first time.
    pass

while True:
    print("\nUniversity Course and Grade Tracker")
    print("1. Add a student")
    print("2. Show all students")
    print("3. Add an instructor")
    print("4. Add a course")
    print("5. Enroll a student")
    print("6. Record a grade")
    print("7. Show all enrollments")
    print("0. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        student_id = input("Student ID: ")
        name = input("Student name: ")
        email = input("Student email: ")

        try:
            student = Student(student_id, name, email)
        except ValueError as error:
            print(error)

        else:
            with open("students.txt", "a", encoding="utf-8") as file:
                file.write(student.student_id + "\n")
                file.write(student.get_name() + "\n")
                file.write(student.email + "\n")

            students.append(student)
            print("Student added.")

    elif choice == "2":
        if len(students) == 0:
            print("No students added yet.")
        else:
            for student in students:
                student.display_details()

    elif choice == "3":
        instructor_id = input("Instructor ID: ")
        instructor_name = input("Instructor name: ")
        instructor_email = input("Instructor email: ")
        department = input("Department: ")

        instructor = Instructor(
            instructor_id, instructor_name, instructor_email, department
        )
        with open("instructors.txt", "a", encoding="utf-8") as file:
            file.write(instructor.instructor_id + "\n")
            file.write(instructor.name + "\n")
            file.write(instructor.email + "\n")
            file.write(instructor.department + "\n")
        instructors.append(instructor)
        print("Instructor added.")


    elif choice == "4":
        instructor_id = input("Instructor ID: ")
        assigned_instructor = None

        for instructor in instructors:
            if instructor.matches_id(instructor_id):
                assigned_instructor = instructor
                break

        if assigned_instructor is None:
            print("Instructor not found. Add the instructor first.")
        else:
            course_id = input("Course ID: ")
            course_name = input("Course name: ")

            course = Course(course_id, course_name, assigned_instructor)
            with open("courses.txt", "a", encoding="utf-8") as file:
                file.write(course.course_id + "\n")
                file.write(course.name + "\n")
                file.write(course.instructor.instructor_id + "\n")
            courses.append(course)
            print("Course added.")
            course.display_details()

    elif choice == "5":
        student_id = input("Student ID: ")
        course_id = input("Course ID: ")

        selected_student = None
        for student in students:
            if student.matches_id(student_id):
                selected_student = student
                break

        selected_course = None
        for course in courses:
            if course.matches_id(course_id):
                selected_course = course
                break

        if selected_student is None:
            print("Student not found.")
        elif selected_course is None:
            print("Course not found.")
        else:
            enrollment = Enrollment(selected_student, selected_course)
            enrollments.append(enrollment)
            print("Student enrolled.")
            enrollment.display_details()

    elif choice == "6":
        student_id = input("Student ID: ")
        course_id = input("Course ID: ")
        selected_enrollment = None

        for enrollment in enrollments:
            if (
                    enrollment.matches_student(student_id)
                    and enrollment.matches_course(course_id)
            ):
                selected_enrollment = enrollment
                break

        if selected_enrollment is None:
            print("Enrollment not found.")
        else:
            try:
                grade = int(input("Grade (0-100): "))
                selected_enrollment.set_grade(grade)
            except ValueError:
                print("Enter a whole number between 0 and 100.")
            else:
                print("Grade recorded.")
                selected_enrollment.display_details()

    elif choice == "7":
        if len(enrollments) == 0:
            print("No enrollments yet.")
        else:
            for enrollment in enrollments:
                enrollment.display_details()
                print()


    elif choice == "0":

        try:

            with open("enrollments.txt", "w", encoding="utf-8") as file:

                for enrollment in enrollments:

                    file.write(enrollment.student.student_id + "\n")

                    file.write(enrollment.course.course_id + "\n")

                    if enrollment.grade is None:

                        file.write("\n")

                    else:

                        file.write(str(enrollment.grade) + "\n")

        except OSError:

            print("Could not save enrollments. Try exiting again.")

        else:

            break
