from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import sys
import os

sys.path.append(os.path.dirname(__file__))
from reviewer import review_code

app = FastAPI(title="Code Reviewer")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health_check():
    return {"status": "Code Reviewer running"}

@app.post("/review")
async def review(payload: dict):
    code = payload.get("code", "")
    language = payload.get("language", "python")
    if not code:
        return {"error": "No code provided"}
    return review_code(code, language)