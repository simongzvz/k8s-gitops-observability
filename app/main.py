import os
import time
from fastapi import FastAPI
from fastapi.responses import PlainTextResponse

app = FastAPI(title="Cloud SRE Demo API", version="1.0.0")
START_TIME = time.time()
REQUEST_COUNT = 0

@app.get("/")
def read_root():
    global REQUEST_COUNT
    REQUEST_COUNT += 1
    return {
        "service": "cloud-api",
        "status": "running",
        "pod": os.getenv("HOSTNAME", "local"),
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/metrics", response_class=PlainTextResponse)
def metrics():
    uptime = round(time.time() - START_TIME, 2)
    return (
        "# HELP cloud_api_requests_total Total HTTP requests to root endpoint\n"
        "# TYPE cloud_api_requests_total counter\n"
        f"cloud_api_requests_total {REQUEST_COUNT}\n"
        "# HELP cloud_api_uptime_seconds Application uptime in seconds\n"
        "# TYPE cloud_api_uptime_seconds gauge\n"
        f"cloud_api_uptime_seconds {uptime}\n"
    )
