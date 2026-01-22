import requests
import json

data = {
    "subject": "Computer Networks",
    "syllabus": ["OSI Model", "TCP/IP", "Routing", "Switching"],
    "exam_date": "2026-02-10",
    "daily_study_hours": 2
}

res = requests.post("http://localhost:8000/planner", json=data)
print(res.json())
