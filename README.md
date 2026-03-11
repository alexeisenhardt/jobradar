# JobRadar

A small API that analyzes job postings using Google's Gemini AI. Send a job posting text, and the API returns structured information: skills required, seniority level, and work location.

## Stack

- **Python** + **FastAPI** — API framework
- **Google Gemini** — AI-powered job posting analysis
- **Docker** — containerization
- **Terraform** — infrastructure as code (Google Cloud)
- **GitHub Actions** — CI/CD with Workload Identity Federation
- **Google Cloud Run** — serverless container hosting

## API

### `GET /health`

Health check endpoint.

```json
{"status": "ok"}
```

### `POST /analyze`

Analyze a job posting and extract structured information.

**Request:**

```json
{
  "job_posting": "We are looking for a senior Python developer with experience in Docker and AWS. The role is hybrid, based in Amsterdam."
}
```

**Response:**

```json
{
  "skills": ["Python", "Docker", "AWS"],
  "seniority": "Senior",
  "work_location": "Hybrid"
}
```

## Local development

### Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)
- A [Gemini API key](https://aistudio.google.com/apikey)

### Setup

```bash
# Install dependencies
uv sync

# Create .env file with your API key
cp .env.example .env
# Edit .env and add your Gemini API key

# Run the server
uv run python main.py
```

The API is available at `http://localhost:8080`. Interactive docs at `http://localhost:8080/docs`.

## Docker

```bash
# Build
docker build -t jobradar .

# Run
docker run --rm -p 8080:8080 -e GEMINI_API_KEY=your-key-here jobradar
```

For Cloud Run deployment, build for the correct platform:

```bash
docker build --platform linux/amd64 -t jobradar .
```

## Infrastructure

All infrastructure is managed with Terraform in the `terraform/` directory:

| Resource | Purpose |
|----------|---------|
| Cloud Run | Hosts the containerized API |
| Artifact Registry | Stores Docker images |
| Secret Manager | Stores the Gemini API key |
| Budget Alert | Email notification at €1/month |

### Deploy from scratch

```bash
cd terraform
terraform init
terraform apply \
  -var="project_id=your-gcp-project-id" \
  -var="billing_account=your-billing-account-id" \
  -var="gemini_api_key=your-key-here"
```

For production, enable the remote backend in `main.tf` to store state in a GCS bucket instead of locally.

### Tear down

```bash
gcloud projects delete <project-id>
```

## CI/CD

Two GitHub Actions workflows:

- **PR Check** (`pr.yml`) — builds the Docker image to validate changes
- **Deploy** (`deploy.yml`) — builds, pushes to Artifact Registry, and deploys to Cloud Run on merge to `main`

Authentication uses Workload Identity Federation — no stored keys. Configure these repository variables in GitHub Settings:

- `GCP_PROJECT_ID` — your Google Cloud project ID
- `WIF_PROVIDER` — Workload Identity Federation provider resource name
- `WIF_SERVICE_ACCOUNT` — service account email for GitHub Actions

## Project structure

```
├── app/
│   ├── __init__.py
│   ├── main.py            # FastAPI app with endpoints
│   ├── schemas.py          # Pydantic request/response models
│   ├── analyzer.py         # Gemini integration
│   └── config.py           # Settings from environment variables
├── terraform/
│   ├── main.tf             # Provider configuration
│   ├── variables.tf        # Input variables
│   ├── cloud_run.tf        # Cloud Run service
│   ├── artifact_registry.tf
│   ├── secret_manager.tf
│   ├── budget.tf           # Budget alert
│   └── outputs.tf          # Output values
├── .github/workflows/
│   ├── pr.yml              # PR validation
│   └── deploy.yml          # Deploy on merge
├── Dockerfile
├── pyproject.toml
└── .env.example
```
