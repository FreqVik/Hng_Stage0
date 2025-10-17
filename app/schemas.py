from pydantic import BaseModel

class ReqResponse(BaseModel):
    status: str
    user: dict
    timestamp: str
    fact: str