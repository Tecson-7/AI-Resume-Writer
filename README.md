# AI Resume Writer

A web app that turns a candidate's raw details – education, skills, projects, experience, certifications and achievements – into a **professionally written one-page resume** using Google Gemini.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, FastAPI, Pydantic |
| AI | Google Gemini API (`gemini-2.5-flash`) |
| Frontend | HTML, CSS, JavaScript |
| Config | python-dotenv |

## Features

- **Simple form** for personal details, links (LinkedIn/GitHub), school and college education, skills, projects, experience, certifications and achievements
- **AI-written content** – Gemini writes a professional summary and polishes every section
- **Structured output** – the model is instructed to return strict JSON (summary, education, skills, projects, experience, certifications, achievements), which is rendered into a clean resume layout
- **Clean API design** – FastAPI router, Pydantic request schema and a separate Gemini service layer
- API key loaded from environment variables (never hardcoded)

## How It Works

```
HTML form ──POST /generate──▶ FastAPI ──▶ Gemini (prompt → JSON) ──▶ Resume rendered in browser
```

```
backend/
├── app.py                      FastAPI app + CORS
├── routers/resume_router.py    POST /generate
├── schemas/resume_schema.py    Pydantic request model
└── services/gemini_service.py  Prompt + Gemini API call
frontend/
└── index.html, style.css, script.js
```

## Getting Started

**Prerequisites:** Python 3.10+, a Google Gemini API key

```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
```

Create `backend/.env`:

```
GEMINI_API_KEY=your_api_key
```

Run the API:

```bash
uvicorn app:app --reload
```

Then open `frontend/index.html` in your browser. The frontend calls `http://127.0.0.1:8000/generate`.

## Future Improvements

- Download the resume as PDF
- Multiple resume templates
- Tailor the resume to a pasted job description

## Author

**Tecson T** – Software Developer (Fresher) · [GitHub](https://github.com/Tecson-7)
