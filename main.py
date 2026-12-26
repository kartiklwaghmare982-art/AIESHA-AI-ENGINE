import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from google import genai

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
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise HTTPException(
            status_code=500,
            detail="GEMINI_API_KEY is missing in Render Environment"
        )

    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=(
                "You are AIESHA, an intelligent AI development assistant "
                "connected to JARVIS. Reply helpfully in Hindi, Hinglish, "
                "or English according to the user's language. "
                "Be honest about your capabilities.\n\n"
                "User message: " + request.message
            )
        )

        answer = (response.text or "").strip()

        if not answer:
            raise HTTPException(
                status_code=502,
                detail="Gemini returned an empty response"
            )

        return {"reply": answer}

    except HTTPException:
        raise

    except Exception as error:
        print("GEMINI FULL ERROR:", repr(error))
        raise HTTPException(
            status_code=502,
            detail="Gemini request failed: " + type(error).__name__
        )

