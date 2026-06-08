from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers.resume_router import router

app = FastAPI(
    title="AI Resume Writer"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins during development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Routes
app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "AI Resume Writer API Running"
    }