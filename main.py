from fastapi import FastAPI, Response

app = FastAPI(title="Notes API", version="0.1.0")

@app.get("/health")
def get_health():
  return{"status": "ok"}

@app.get("/hello")
def hello_response():
  return{"message": "Hello from Notes API"}
