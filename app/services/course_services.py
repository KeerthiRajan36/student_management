from sqlalchemy.orm import Session
from app.models.course import Course

def create_course(db: Session, course):
    new_course = Course(
        course_name=course.course_name,
        department=course.department
    )

    db.add(new_course)
    db.commit()
    db.refresh(new_course)

    return new_course


def get_courses(db: Session):
    return db.query(Course).all()


def update_course(db: Session, course_id: int, updated_course):
    course = db.query(Course).filter(Course.id == course_id).first()

    if not course:
        return None

    course.course_name = updated_course.course_name
    course.department = updated_course.department

    db.commit()
    db.refresh(course)

    return course


def delete_course(db: Session, course_id: int):
    course = db.query(Course).filter(Course.id == course_id).first()

    if not course:
        return None

    db.delete(course)
    db.commit()

    return course