from datetime import datetime
from fastapi import HTTPException
from ai.gemini_client import generate_study_plan
from models import StudyPlanRequest

def create_study_plan(request: StudyPlanRequest) -> dict:

    try:
        datetime.strptime(request.exam_date, "%Y-%m-%d")
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="exam_date must be YYYY-MM-DD"
        )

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

    return generate_study_plan(prompt)
