[README.md](https://github.com/user-attachments/files/36415430/README.md)
# University Enrollment System

A menu-driven Python application for a university department to keep track of students, instructors, courses, enrollments, and grades. It stores records in local text files and loads them the next time it runs.

## Requirements and setup

- Python 3 installed on your computer.
- Download or clone this repository and keep the Python modules and any sample text files together in the project folder.

Open a terminal in the project folder and run:

```bash
python main.py
```

If your system uses `python3`, run `python3 main.py`. In PyCharm, open the project folder and run `main.py`.

## Features

| Menu option | What it does |
| --- | --- |
| 1 | Adds a student |
| 2 | Displays all students |
| 3 | Adds an instructor |
| 4 | Creates a course and assigns it to an existing instructor |
| 5 | Enrolls an existing student in a course |
| 6 | Records a whole-number grade from 0 to 100 |
| 7 | Displays all enrollments and their grades |
| 0 | Saves enrollments and grades, then exits |

## Example usage

Use IDs that are free in your copy of the project.

1. Choose **1** and add student `S201`, Alex Lee, with email `alex@example.com`.
2. Choose **3** and add instructor `I201`, Sam Patel, with email `sam@example.com` and department `Computer Science`.
3. Choose **4** and enter instructor ID `I201`, course ID `C201`, and course name `Python Basics`.
4. Choose **5** and enter `S201` and `C201`. The program displays `Student enrolled.`
5. Choose **6**, enter the same student and course IDs, and give the student a grade of `85`. The program displays `Grade recorded.`
6. Choose **7** to see Alex Lee enrolled in Python Basics with a grade of 85.

Try entering `101` in option **6**. The program displays `Enter a whole number between 0 and 100.` and keeps the previous grade. Choose **0** when you finish to save the enrollment and its grade.

## Project files

| File | Purpose |
| --- | --- |
| `main.py` | Runs the menu and handles loading and saving records |
| `student.py` | Defines the `Student` class |
| `instructor.py` | Defines the `Instructor` class |
| `course.py` | Defines the `Course` class and its instructor relationship |
| `enrollment.py` | Defines the `Enrollment` class, which links a student to a course and stores the grade |
| `students.txt`, `instructors.txt`, `courses.txt`, `enrollments.txt` | Store the records between runs |
