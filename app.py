from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from datetime import datetime

app = FastAPI(title="Smart Attendance System")

class AttendanceRecord(BaseModel):
    student_id: str
    name: str
    status: str # Present or Absent

class AttendanceResponse(AttendanceRecord):
    timestamp: str

# In-memory database for simplicity
fake_db: List[AttendanceResponse] = []

@app.get("/")
def read_root():
    return {"message": "Welcome to the Smart Attendance System! v1.0.0"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/attendance", response_model=AttendanceResponse)
def mark_attendance(record: AttendanceRecord):
    if record.status not in ["Present", "Absent"]:
        raise HTTPException(status_code=400, detail="Status must be Present or Absent")
    
    new_record = AttendanceResponse(
        **record.dict(),
        timestamp=datetime.now().isoformat()
    )
    fake_db.append(new_record)
    return new_record

@app.get("/records", response_model=List[AttendanceResponse])
def get_records():
    return fake_db
