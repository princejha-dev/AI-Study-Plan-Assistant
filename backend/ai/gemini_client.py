from google import genai
from fastapi import HTTPException
import json
import uuid
import os
from dotenv import load_dotenv

load_dotenv()


API_KEY=os.getenv('GEMINI_API_KEY')

client = genai.Client(api_key=API_KEY)

def generate_study_plan(prompt: str) -> dict:
    try:
        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=prompt
        )
    except Exception:
        raise HTTPException(status_code=502, detail="AI service unavailable")

    text = response.text.strip()

    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        try:
            start = text.find("{")
            end = text.rfind("}") + 1
            data = json.loads(text[start:end])
        except Exception:
            raise HTTPException(status_code=502, detail="Invalid AI response")

    data["planID"] = data.get("planID", str(uuid.uuid4()))
    return data
