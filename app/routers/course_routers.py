from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import SessionLocal
from app.schemas.course import CourseCreate
from app.services import course_services

router = APIRouter(prefix="/courses", tags=["Courses"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_course(course: CourseCreate,
                  db: Session = Depends(get_db)):
    return course_services.create_course(db, course)


@router.get("/")
def get_courses(db: Session = Depends(get_db)):
    return course_services.get_courses(db)


@router.put("/{course_id}")
def update_course(course_id: int,
                  course: CourseCreate,
                  db: Session = Depends(get_db)):
    return course_services.update_course(db, course_id, course)


@router.delete("/{course_id}")
def delete_course(course_id: int,
                  db: Session = Depends(get_db)):
    return course_services.delete_course(db, course_id)