from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, List

app = FastAPI(title="WARREN-C Skills Ranking API", version="1.0")

# ----- Data Models -----
class Candidate(BaseModel):
    name: str
    skills: Dict[str, float]

class Job(BaseModel):
    role: str
    required_skills: Dict[str, float]

class RequestBody(BaseModel):
    job: Job
    candidates: List[Candidate]


# ----- Core Logic -----
def compute_skill_score(candidate_skills: Dict[str, float], required_skills: Dict[str, float]):
    breakdown = []
    total_score = 0.0

    for skill, req_weight in required_skills.items():
        cand_score = candidate_skills.get(skill, 0)
        contribution = round(cand_score * req_weight, 2)
        total_score += contribution
        breakdown.append({
            "skill": skill,
            "candidate_level": cand_score,
            "required_weight": req_weight,
            "contribution": contribution,
            "explanation": f"{skill}: candidate {cand_score} × weight {req_weight} = {contribution}"
        })

    total_score = round(total_score, 2)
    return total_score, breakdown


# ----- API Endpoint -----
@app.post("/api/v1/skills_score")
def rank_candidates(req: RequestBody):
    job = req.job
    candidates = req.candidates

    ranked = []
    for cand in candidates:
        total, breakdown = compute_skill_score(cand.skills, job.required_skills)
        ranked.append({
            "name": cand.name,
            "skills_score": total,
            "breakdown": breakdown
        })

    # Sort high to low
    ranked.sort(key=lambda x: x["skills_score"], reverse=True)
    top3 = ranked[:3]

    return {
        "role": job.role,
        "scoring_factor": "Skills",
        "candidates_ranked": top3,
        "explainability": "Each candidate’s skill score is the sum of (candidate skill × required skill weight)."
    }
