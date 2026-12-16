import json
from datetime import datetime
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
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


# Only these files are public, so your code and messages stay private
MEDIA = {
    "Ani.mp4", "College LOGO.png", "Hackathon.jpg", "Hobbies.jpg", "Intouch CX.jpg", "Logo.jpg",
    "My pic.jpeg", "Teleperformance.jpg", "Waste food.jpg", "hospital.png", "language.png",
}
FOLDERS = ["", "College", "Job", "Language and hbbies", "My pics", "projects"]


@app.get("/{name}")
def media(name: str):
    if name in MEDIA:
        for folder in FOLDERS:  # works with or without folders
            path = BASE / folder / name
            if path.is_file():
                return FileResponse(path)
    raise HTTPException(status_code=404)
