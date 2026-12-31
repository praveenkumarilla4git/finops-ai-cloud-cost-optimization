
# FinOps AI - Intelligent Cloud Cost Optimization Platform

## Overview

FinOps AI is a cloud cost visibility and optimization platform designed to help organizations understand cloud expenditure, analyze service-level costs, and identify optimization opportunities.

The project is being developed incrementally, starting with a Python FastAPI backend and progressing towards AWS billing integration, cost analytics, infrastructure automation, and AI-assisted recommendations.

## Business Objectives

- Monitor cloud service expenditure.
- Analyze monthly cloud costs by service.
- Identify high-cost cloud services.
- Support data-driven cloud cost optimization.
- Introduce AI-assisted recommendations.

## Current Implementation

### Technology Stack

- Python
- FastAPI
- Uvicorn
- REST APIs

### Available API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Application welcome |
| GET | `/health` | Health check |
| GET | `/api/v1/costs` | Retrieve sample cloud costs |
| GET | `/api/v1/costs/analysis` | Analyze service costs |

### Sample Cost Data

The backend currently uses illustrative cost data for:

- Amazon EC2
- Amazon S3
- Amazon RDS
- AWS Lambda

These values are hardcoded sample data. They are not retrieved from an actual AWS account.

## Project Structure

```text
finops-ai-cloud-cost-optimization/
|-- finops-ai/
|   |-- backend/
|   |   |-- main.py
|   |-- frontend/
|   |-- database/
|-- .gitignore
|-- README.md
```

## Local Setup

### Prerequisites

- Python 3.13 or compatible version
- pip

### Install Dependencies

From the repository root:

```powershell
cd finops-ai/backend
.\venv\Scripts\python.exe -m pip install fastapi uvicorn
```

### Start Backend

```powershell
.\venv\Scripts\python.exe -m uvicorn main:app --reload
```

### Application URLs

- Application: http://127.0.0.1:8000/
- Health: http://127.0.0.1:8000/health
- Cost API: http://127.0.0.1:8000/api/v1/costs
- Cost Analysis: http://127.0.0.1:8000/api/v1/costs/analysis
- Swagger UI: http://127.0.0.1:8000/docs

## Development Roadmap

The following features are planned:

- AWS Cost Explorer integration
- Database integration
- Frontend dashboard
- Cloud cost trend analysis
- Terraform infrastructure automation
- Docker containerization
- CI/CD pipeline
- Monitoring and observability
- AI-assisted cost optimization recommendations

## Security

- Never commit AWS credentials or private keys.
- Use IAM roles and least-privilege permissions.
- Keep sensitive configuration outside source control.
- Review files before publishing.
- Use a secure secrets-management solution.

## Project Status

Early development. FastAPI backend and sample cost-analysis APIs are implemented.

---

Project: FinOps AI - Intelligent Cloud Cost Optimization Platform
