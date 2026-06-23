from pydantic import BaseModel, EmailStr


class Student(BaseModel):
    name: str
    email: str
    branch: str

    class Config:
        from_attributes = True