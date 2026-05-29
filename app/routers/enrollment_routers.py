from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import SessionLocal
from app.schemas.enrollment import EnrollmentCreate
from app.services import enrollment_services

router = APIRouter(prefix="/enrollments", tags=["Enrollments"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def enroll_student(enrollment: EnrollmentCreate,
                   db: Session = Depends(get_db)):
    return enrollment_services.enroll_student(db, enrollment)


@router.get("/")
def get_enrollments(db: Session = Depends(get_db)):
    return enrollment_services.get_enrollments(db)