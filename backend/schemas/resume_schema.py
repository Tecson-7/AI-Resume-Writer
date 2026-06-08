from pydantic import BaseModel


class ResumeRequest(BaseModel):

    full_name: str
    email: str
    phone: str
    location: str

    linkedin: str
    github: str

    school_name: str
    school_grade: str

    college_name: str
    degree: str
    cgpa: str
    graduation_year: str

    skills: str

    projects: str

    experience: str

    certifications: str

    achievements: str