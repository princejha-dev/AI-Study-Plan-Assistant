import requests
import json

data = {
    "subject": "python",
    "syllabus": ["Itroduction", "function and loops", "error handling", "file handling"],
    "exam_date": "2026-01-30",
    "daily_study_hours": 4
}

res = requests.post("http://localhost:8000/planner", json=data)
print(res.json())

