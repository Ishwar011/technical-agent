from pydantic import BaseModel


class TechnicalResponse(BaseModel):
    response_type: str
    content: dict
    explanation: str
    confidence: float
    warnings: list[str]
    tools_used: list[str]