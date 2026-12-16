import json
from datetime import datetime
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

BASE = Path(__file__).parent
app = FastAPI()


class Message(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$", max_length=200)
    message: str = Field(min_length=1, max_length=2000)


@app.post("/api/contact")
def contact(data: Message):
    entry = {"time": datetime.now().isoformat(timespec="seconds"), **data.model_dump()}
    with open(BASE / "messages.txt", "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return {"ok": True}


@app.get("/")
def home():
    return FileResponse(BASE / "index.html")


@app.get("/style.css")
def style():
    return FileResponse(BASE / "style.css")


# Only the media folders are public, so your code and messages stay private
for folder in ["College", "Job", "Language and hbbies", "My pics", "projects"]:
    app.mount(f"/{folder}", StaticFiles(directory=BASE / folder), name=folder)
