from sqlalchemy.orm import Session
from app.models.enrollment import Enrollment

def enroll_student(db: Session, enrollment):

    existing_enrollment = db.query(Enrollment).filter(
        Enrollment.student_id == enrollment.student_id,
        Enrollment.course_id == enrollment.course_id
    ).first()

    if existing_enrollment:
        return "Student already enrolled"

    new_enrollment = Enrollment(
        student_id=enrollment.student_id,
        course_id=enrollment.course_id
    )

    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)

    return new_enrollment


def get_enrollments(db: Session):
    return db.query(Enrollment).all()