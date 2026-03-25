from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class InputData(BaseModel):
    data: str

@app.get("/")
def home():
    return {"message": "API is running"}

@app.post("/predict")
def predict(input: InputData):
    text = input.data.lower()

    # AI giả lập (rule-based)
    if "good" in text:
        result = "positive"
    elif "bad" in text:
        result = "negative"
    else:
        result = "neutral"

    return {"prediction": result}