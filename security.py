import os
import secrets
from fastapi import Header, HTTPException

def verify_api_key(x_api_key: str = Header(default=None)):
    expected = os.getenv("MOON_API_KEY")

    if not expected:
        raise HTTPException(
            status_code=503,
            detail="API authentication not configured"
        )

    if not x_api_key or not secrets.compare_digest(
        x_api_key, expected
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid API key"
        )

    return True