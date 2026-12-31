from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Nexus360 API",
    description="Enterprise Reporting Platform",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "nexus360-api"
    }


@app.get("/api/v1/sales/summary")
def sales_summary():
    return {
        "dataMode": "mock",
        "totalRevenue": 1250000,
        "totalOrders": 8500,
        "averageOrderValue": 147.06,
        "growth": 12.5
    }