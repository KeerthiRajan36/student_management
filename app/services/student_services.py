from sqlalchemy.orm import Session
from app.models.student import Student

def create_student(db: Session, student):
    new_student = Student(
        name=student.name,
        email=student.email,
        age=student.age
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


def get_students(db: Session):
    return db.query(Student).all()


def update_student(db: Session, student_id: int, updated_student):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        return None

    student.name = updated_student.name
    student.email = updated_student.email
    student.age = updated_student.age

    db.commit()
    db.refresh(student)

    return student


def delete_student(db: Session, student_id: int):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        return None

    db.delete(student)
    db.commit()

    return student