from pydantic import BaseModel


class TechnicalRequest(BaseModel):
    query: str
    query_type: str | None = None
    language: str = "Python"
    schema_path: str | None = None
    error_context: str | None = None
    code: str | None = None