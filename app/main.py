from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="SmartDocs Ai",
    description="API for an AI-powered document assistant",
    version="1.0.0"
)

@app.get("/")
def home():
    return{
        "message": "Welcome to SmartDocs AI API",
        "status": "running"
    }

app.include_router(router)