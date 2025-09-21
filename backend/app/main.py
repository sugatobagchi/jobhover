# backend/app/main.py
from fastapi import FastAPI
from pydantic import BaseModel
import os

app = FastAPI(title="jobhover backend")


@app.get("/")
async def root():
    return {"message": "jobhover backend running"}


@app.get("/health")
async def health():
    return {"status": "ok", "db": bool(os.getenv("DATABASE_URL"))}
