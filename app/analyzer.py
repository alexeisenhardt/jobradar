from google import genai

from app.config import settings
from app.schemas import AnalyzeResponse

PROMPT_TEMPLATE = """\
Analyze the following job posting and extract structured information.

Respond ONLY with valid JSON matching this exact schema:
{{
  "skills": ["skill1", "skill2", ...],
  "seniority": "Junior | Medior | Senior | Lead | Not specified",
  "work_location": "Remote | Hybrid | On-site | Not specified"
}}

Rules:
- "skills" should list specific technical and professional skills mentioned.
- "seniority" should be one of: Junior, Medior, Senior, Lead, or "Not specified".
- "work_location" should be one of: Remote, Hybrid, On-site, or "Not specified".

Job posting:
{job_posting}
"""

client = genai.Client(api_key=settings.gemini_api_key)


def analyze_job_posting(job_posting: str) -> AnalyzeResponse:
    response = client.models.generate_content(
        model=settings.gemini_model,
        contents=PROMPT_TEMPLATE.format(job_posting=job_posting),
        config=genai.types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=AnalyzeResponse,
        ),
    )
    return AnalyzeResponse.model_validate_json(response.text)
