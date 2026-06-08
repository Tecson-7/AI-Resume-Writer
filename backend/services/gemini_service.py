from google import genai
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_resume(data):

    prompt = f"""
    You are an expert resume writer.

    Create a professional one-page resume.

    Candidate Information:

    Full Name: {data.full_name}
    Email: {data.email}
    Phone: {data.phone}
    Location: {data.location}

    LinkedIn: {data.linkedin}
    GitHub: {data.github}

    School Name: {data.school_name}
    School Grade: {data.school_grade}

    College Name: {data.college_name}
    Degree: {data.degree}
    CGPA: {data.cgpa}
    Graduation Year: {data.graduation_year}

    Skills:
    {data.skills}

    Projects:
    {data.projects}

    Experience:
    {data.experience}

    Certifications:
    {data.certifications}

    Achievements:
    {data.achievements}

    Return ONLY JSON.

    {{
        "summary":"",
        "education":"",
        "skills":"",
        "projects":"",
        "experience":"",
        "certifications":"",
        "achievements":""
    }}

    Do not return markdown.
    """

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        text = response.text

        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

        return json.loads(text)

    except Exception as e:

        return {
            "summary": f"Error: {str(e)}",
            "education": "",
            "skills": "",
            "projects": "",
            "experience": "",
            "certifications": "",
            "achievements": ""
        }