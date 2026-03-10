from pydantic import BaseModel


class AnalyzeRequest(BaseModel):
    job_posting: str


class AnalyzeResponse(BaseModel):
    skills: list[str]
    seniority: str
    work_location: str
