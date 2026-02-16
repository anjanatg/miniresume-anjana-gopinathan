from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from pydantic import BaseModel
from typing import Optional
from uuid import uuid4

app = FastAPI()

# In-memory storage
candidates = []

# Health check
@app.get("/health")
def health_check():
    return {"status": "ok"}

# Candidate Model
class Candidate(BaseModel):
    id: str
    full_name: str
    dob: str
    contact_number: str
    contact_address: str
    education_qualification: str
    graduation_year: int
    years_of_experience: float
    skill_set: str

# Add Candidate
@app.post("/candidates")
async def add_candidate(
    full_name: str = Form(...),
    dob: str = Form(...),
    contact_number: str = Form(...),
    contact_address: str = Form(...),
    education_qualification: str = Form(...),
    graduation_year: int = Form(...),
    years_of_experience: float = Form(...),
    skill_set: str = Form(...),
    resume: UploadFile = File(...)
):
    candidate_id = str(uuid4())

    candidate = Candidate(
        id=candidate_id,
        full_name=full_name,
        dob=dob,
        contact_number=contact_number,
        contact_address=contact_address,
        education_qualification=education_qualification,
        graduation_year=graduation_year,
        years_of_experience=years_of_experience,
        skill_set=skill_set
    )

    candidates.append(candidate)

    return {"message": "Candidate added successfully", "id": candidate_id}

@app.get("/candidates")
def list_candidates(
    skill: Optional[str] = None,
    experience: Optional[float] = None,
    graduation_year: Optional[int] = None
):
    results = candidates

    if skill:
        results = [c for c in results if skill.lower() in c.skill_set.lower()]

    if experience is not None:
        results = [c for c in results if c.years_of_experience >= experience]

    if graduation_year:
        results = [c for c in results if c.graduation_year == graduation_year]

    return results

@app.get("/candidates/{candidate_id}")
def get_candidate(candidate_id: str):
    for candidate in candidates:
        if candidate.id == candidate_id:
            return candidate

    raise HTTPException(status_code=404, detail="Candidate not found")

@app.delete("/candidates/{candidate_id}")
def delete_candidate(candidate_id: str):
    for candidate in candidates:
        if candidate.id == candidate_id:
            candidates.remove(candidate)
            return {"message": "Candidate deleted successfully"}

    raise HTTPException(status_code=404, detail="Candidate not found")
