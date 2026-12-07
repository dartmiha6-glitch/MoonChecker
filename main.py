
from fastapi import FastAPI, Depends
from database import Base, engine
from security import verify_api_key

app = FastAPI(
    title="MoonChecker",
    version="0.1.0"
)

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {
        "name": "MoonChecker",
        "status": "online"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/partner/status")
def partner_status(
    authenticated: bool = Depends(verify_api_key)
):
    return {
        "authenticated": authenticated,
        "message": "Partner API active"
    }
