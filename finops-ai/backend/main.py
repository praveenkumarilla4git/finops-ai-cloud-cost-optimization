
from fastapi import FastAPI

app = FastAPI(
    title="FinOps AI Platform",
    description="Intelligent Cloud Cost Optimization Platform",
    version="1.0.0"
)


# --------------------------------------------------
# 1. Basic Application Endpoints
# --------------------------------------------------

@app.get("/")
def home():
    return {
        "message": "Welcome to FinOps AI Platform",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# --------------------------------------------------
# 2. Sample AWS Cloud Cost Data
# --------------------------------------------------

aws_cost_data = [
    {
        "service": "Amazon EC2",
        "monthly_cost": 450.00,
        "currency": "USD"
    },
    {
        "service": "Amazon S3",
        "monthly_cost": 85.00,
        "currency": "USD"
    },
    {
        "service": "Amazon RDS",
        "monthly_cost": 220.00,
        "currency": "USD"
    },
    {
        "service": "AWS Lambda",
        "monthly_cost": 35.00,
        "currency": "USD"
    }
]


# --------------------------------------------------
# 3. Cloud Cost API
# --------------------------------------------------

@app.get("/api/v1/costs")
def get_cloud_costs():

    total_cost = sum(
        item["monthly_cost"] for item in aws_cost_data
    )

    return {
        "project": "FinOps AI",
        "period": "Monthly",
        "currency": "USD",
        "total_monthly_cost": round(total_cost, 2),
        "services": aws_cost_data
    }


# --------------------------------------------------
# 4. Cloud Cost Analysis API
# --------------------------------------------------

@app.get("/api/v1/costs/analysis")
def analyze_cloud_costs():

    if not aws_cost_data:
        return {
            "total_monthly_cost": 0,
            "highest_cost_service": None,
            "service_analysis": []
        }

    total_cost = sum(
        item["monthly_cost"] for item in aws_cost_data
    )

    highest_cost_service = max(
        aws_cost_data,
        key=lambda item: item["monthly_cost"]
    )

    service_analysis = []

    for item in aws_cost_data:

        percentage = (
            (item["monthly_cost"] / total_cost) * 100
            if total_cost > 0 else 0
        )

        service_analysis.append({
            "service": item["service"],
            "monthly_cost": item["monthly_cost"],
            "cost_percentage": round(percentage, 2)
        })

    return {
        "project": "FinOps AI",
        "total_monthly_cost": round(total_cost, 2),
        "currency": "USD",
        "highest_cost_service": highest_cost_service["service"],
        "service_analysis": service_analysis
    }
