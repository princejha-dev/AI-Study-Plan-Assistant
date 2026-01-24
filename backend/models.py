from pydantic import BaseModel, Field
from typing import List

class StudyPlanRequest(BaseModel):
    subject: str = Field(..., min_length=2)
    syllabus: List[str] = Field(..., min_items=1)
    exam_date: str
    daily_study_hours: int = Field(..., ge=1, le=12)

class DailyPlan(BaseModel):
    day: int
    topics: List[str]
    hours: int

class StudyPlanResponse(BaseModel):
    planID: str
    subject: str
    dailyPlan: List[DailyPlan]
    note: str
