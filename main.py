from fastapi import FastAPI, Response
from pydantic import BaseModel, Field

app = FastAPI(title="Notes API", version="0.1.0")

class NoteCreate(BaseModel):
  title: str = Field(min_length=1, max_length=80)
  content: str = Field(min_length=1, max_length=500)

notes: list[dict] = []
next_id: int = 1

@app.get("/notes")
def get_notes():
  return notes

@app.post("/notes", status_code=201)
def create_note(note: NoteCreate):
  global next_id
  new_note = {"id": next_id, "title": note.title, "content": note.content}
  notes.append(new_note)
  next_id +=1
  return new_note

@app.get("/health")
def get_health():
  return{"status": "ok"}

@app.get("/hello")
def hello_response():
  return{"message": "Hello from Notes API"}
