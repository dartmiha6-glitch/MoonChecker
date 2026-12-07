from fastapi import FastAPI

app = FastAPI(
    title="MoonChecker",
    description="FiveM Forensic Analysis API",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "name": "MoonChecker",
        "status": "online",
        "version": "0.1.0"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}