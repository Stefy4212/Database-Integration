from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, joinedload
from models import Department, Student, Course, Enrollment

DATABASE_URL = "postgresql://postgres:Stefy%40123@localhost:5432/college_db_orm"

engine = create_engine(DATABASE_URL, echo=True)
Session = sessionmaker(bind=engine)
session = Session()


# ---------------- INSERT ----------------

def insert_departments():
    if session.query(Department).count() == 0:
        session.add_all([
            Department(department_id=1, dept_name="Computer Science"),
            Department(department_id=2, dept_name="Electronics"),
            Department(department_id=3, dept_name="Mechanical")
        ])
        session.commit()
        print("Departments inserted")
    else:
        print("Departments already exist")


def insert_students():
    if session.query(Student).count() == 0:
        session.add_all([
            Student(student_id=1, first_name="Rahul", last_name="Kumar",
                    email="rahul@gmail.com", enrollment_year=2023, department_id=1),

            Student(student_id=2, first_name="Priya", last_name="Sharma",
                    email="priya@gmail.com", enrollment_year=2023, department_id=1),

            Student(student_id=3, first_name="Arun", last_name="Raj",
                    email="arun@gmail.com", enrollment_year=2022, department_id=2),

            Student(student_id=4, first_name="Sneha", last_name="Reddy",
                    email="sneha@gmail.com", enrollment_year=2023, department_id=2),

            Student(student_id=5, first_name="Kiran", last_name="Das",
                    email="kiran@gmail.com", enrollment_year=2024, department_id=3)
        ])
        session.commit()
        print("Students inserted")
    else:
        print("Students already exist")


def insert_courses():
    if session.query(Course).count() == 0:
        session.add_all([
            Course(course_id=101, course_name="Python", credits=4),
            Course(course_id=102, course_name="DBMS", credits=3),
            Course(course_id=103, course_name="AI", credits=4)
        ])
        session.commit()
        print("Courses inserted")
    else:
        print("Courses already exist")


def insert_enrollments():
    if session.query(Enrollment).count() == 0:
        session.add_all([
            Enrollment(enrollment_id=1, student_id=1, course_id=101, grade="A"),
            Enrollment(enrollment_id=2, student_id=2, course_id=102, grade="B"),
            Enrollment(enrollment_id=3, student_id=3, course_id=103, grade="A"),
            Enrollment(enrollment_id=4, student_id=4, course_id=101, grade="A")
        ])
        session.commit()
        print("Enrollments inserted")
    else:
        print("Enrollments already exist")


# ---------------- READ ----------------

def read_students():
    students = session.query(Student).join(Department).filter(
        Department.dept_name == "Computer Science"
    ).all()

    for s in students:
        print(s.first_name, s.last_name)


def read_enrollments():
    enrollments = session.query(Enrollment).options(
        joinedload(Enrollment.student),
        joinedload(Enrollment.course)
    ).all()

    for e in enrollments:
        print(e.student.first_name, "->", e.course.course_name)


# ---------------- UPDATE ----------------

def update_student():
    student = session.query(Student).filter_by(
        email="rahul@gmail.com"
    ).first()

    if student:
        student.enrollment_year = 2025
        session.commit()
        print("Student updated")


# ---------------- DELETE ----------------

def delete_enrollment():
    enrollment = session.query(Enrollment).filter_by(
        enrollment_id=4
    ).first()

    if enrollment:
        session.delete(enrollment)
        session.commit()
        print("Enrollment deleted")


# ---------------- RUN ----------------

insert_departments()
insert_students()
insert_courses()
insert_enrollments()

read_students()
read_enrollments()

update_student()

delete_enrollment()

session.close()

"""
Task 3 - N+1 Query Optimization

Before joinedload:
Multiple SQL queries were executed (N+1 problem).

After joinedload:
Only one SQL query is executed using JOIN,
which improves performance.
"""