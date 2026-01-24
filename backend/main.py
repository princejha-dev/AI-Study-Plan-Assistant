from fastapi import FastAPI, HTTPException
from models import StudyPlanRequest, StudyPlanResponse
from fastapi.middleware.cors import CORSMiddleware
from services.study_plan_service import create_study_plan

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/planner", response_model=StudyPlanResponse)
def planner(request: StudyPlanRequest):
    try:
        return create_study_plan(request)
    except HTTPException as e:
        raise e
    except Exception:
        raise HTTPException(status_code=500, detail="Internal server error")

@app.get("/health")
def health():
    return {"status": "ok"}
