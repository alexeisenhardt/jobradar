from fastapi import FastAPI

from app.analyzer import analyze_job_posting
from app.schemas import AnalyzeRequest, AnalyzeResponse

app = FastAPI(
    title="JobRadar",
    description="Analyze job postings with Gemini AI",
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/analyze", response_model=AnalyzeResponse)
def analyze(request: AnalyzeRequest):
    return analyze_job_posting(request.job_posting)
