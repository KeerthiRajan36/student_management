from fastapi import FastAPI

from app.database.connection import engine
from app.database.base import Base

from app.routers import course_routers, enrollment_routers, student_routers

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Course Management System")

app.include_router(student_routers.router)
app.include_router(course_routers.router)
app.include_router(enrollment_routers.router)


@app.get("/")
def home():
    return {"message": "Student Course Management API Running"}
