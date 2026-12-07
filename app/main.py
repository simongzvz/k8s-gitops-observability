import os
from fastapi import FastAPI

app = FastAPI(title="Cloud Native API", version="1.0.0")
request_count = 0

@app.get("/")
def read_root():
    global request_count
    request_count += 1
    return {
        "service": "cloud-api",
        "status": "running",
        "environment": os.getenv("APP_ENV", "production")
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/metrics")
def metrics():
    return f"# HELP cloud_api_requests_total Total HTTP requests\n# TYPE cloud_api_requests_total counter\ncloud_api_requests_total {request_count}\n"
