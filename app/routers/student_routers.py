from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import SessionLocal
from app.schemas.student import StudentCreate
from app.services import student_services

router = APIRouter(prefix="/students", tags=["Students"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    return student_services.create_student(db, student)


@router.get("/")
def get_students(db: Session = Depends(get_db)):
    return student_services.get_students(db)


@router.put("/{student_id}")
def update_student(student_id: int,
                   student: StudentCreate,
                   db: Session = Depends(get_db)):
    return student_services.update_student(db, student_id, student)


@router.delete("/{student_id}")
def delete_student(student_id: int,
                   db: Session = Depends(get_db)):
    return student_services.delete_student(db, student_id)