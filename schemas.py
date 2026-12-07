from pydantic import BaseModel, Field
from typing import Optional

class BanCreate(BaseModel):
    server_name: str = Field(min_length=2, max_length=100)
    player_identifier_hash: str = Field(min_length=64, max_length=64)
    reason: str = Field(min_length=3, max_length=500)
    evidence_url: Optional[str] = None

class BanResponse(BaseModel):
    id: int
    server_name: str
    reason: str
    status: str

    class Config:
        from_attributes = True