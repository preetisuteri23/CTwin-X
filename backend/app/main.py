
from fastapi import FastAPI

app = FastAPI(
    title="CyberTwin-X API",
    description="Context-Aware Network Security and Digital Twin Framework",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "project": "CyberTwin-X",
        "message": "Welcome to CyberTwin-X API",
        "status": "Running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "CyberTwin-X Backend"
    }
