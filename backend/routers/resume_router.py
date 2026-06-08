from fastapi import APIRouter
from schemas.resume_schema import ResumeRequest
from services.gemini_service import generate_resume

router = APIRouter()

@router.post("/generate")
def generate(data: ResumeRequest):

    resume = generate_resume(data)

    return resume