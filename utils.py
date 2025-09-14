# utils.py
import uuid
import json
import os
from datetime import datetime

TRANSCRIPT_DIR = os.path.join(os.path.dirname(__file__), "transcripts")
os.makedirs(TRANSCRIPT_DIR, exist_ok=True)

def new_interview_id():
    return str(uuid.uuid4())

def save_transcript(interview_id: str, data: dict):
    path = os.path.join(TRANSCRIPT_DIR, f"{interview_id}.json")
    data["_saved_at"] = datetime.utcnow().isoformat() + "Z"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    return path
