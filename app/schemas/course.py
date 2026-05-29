from pydantic import BaseModel

class CourseCreate(BaseModel):
    course_name: str
    department: str

class CourseResponse(CourseCreate):
    id: int

    class Config:
        from_attributes = True