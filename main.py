from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AIESHA AI ENGINE")

class TaskRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {
        "status": "online",
        "engine": "AIESHA",
        "message": "AIESHA AI Engine is ready"
    }

@app.post("/chat")
def chat(request: TaskRequest):
    return {
        "reply": "AIESHA received your message: " + request.message
    }
