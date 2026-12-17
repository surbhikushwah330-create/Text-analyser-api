
import os
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(
    title="Text Analyzer API",
    description="Analyze text using a simple API",
    version="1.0.0"
)

API_KEY = os.getenv("API_KEY")

class TextRequest(BaseModel):
    text: str = Field(min_length=1, max_length=5000)

@app.get("/")
def home():
    return {
        "status": "success",
        "message": "Text Analyzer API is ready"
    }

@app.post("/analyze")
def analyze(data: TextRequest, x_api_key: str = Header(None)):
    if not API_KEY or x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")

    text = data.text.strip()

    if not text:
        raise HTTPException(status_code=400, detail="Text cannot be empty")

    return {
        "status": "success",
        "words": len(text.split()),
        "characters": len(text),
        "sentences": text.count(".") + text.count("?") + text.count("!")
}
  
