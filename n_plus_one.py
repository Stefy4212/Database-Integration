from sqlalchemy.orm import sessionmaker, joinedload
from models import engine, Enrollment

Session = sessionmaker(bind=engine)
session = Session()

enrollments = session.query(Enrollment).options(
    joinedload(Enrollment.student),
    joinedload(Enrollment.course)
).all()

for e in enrollments:
    print(e.student.student_name, "->", e.course.course_name)

session.close()