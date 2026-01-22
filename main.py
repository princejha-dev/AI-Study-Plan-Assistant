from fastapi import FastAPI
from pydantic import BaseModel
from google import genai
from dotenv import load_dotenv
import json
import os

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY)

class StudyPlanRequest(BaseModel):
    subject: str
    syllabus: list[str]
    exam_date: str
    daily_study_hours: int

class StudyPlanResponse(BaseModel):
    planID: str
    subject: str
    dailyPlan: list
    note: str

app = FastAPI()

@app.post("/planner", response_model=StudyPlanResponse)
def planner(request: StudyPlanRequest):

    prompt = f"""
        You are an expert study planner.

        Create a study plan for {request.subject}.

        Topics: {request.syllabus}
        Exam date: {request.exam_date}
        Daily study hours: {request.daily_study_hours}

        Return ONLY JSON with keys:
        planID, subject, dailyPlan, note

        dailyPlan should be an array of objects like:
        [
        {{"day": 1, "topics": ["..."], "hours": 3}},
        ...
        ]
        """

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=prompt
    )

    output_text = response.text

    # parse json safely
    try:
        data = json.loads(output_text.strip())
    except:
        start = output_text.find("{")
        end = output_text.rfind("}") + 1
        data = json.loads(output_text[start:end])

    return StudyPlanResponse(**data)

@app.get('/health')
def health():
    return {'status': 'ok'}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
