from fastapi import FastAPI
from pydantic import BaseModel, Field, StrictInt

app = FastAPI(title="SpecGuard Core", version="0.1.0")


class EventPayload(BaseModel):
    attendee_count: StrictInt = Field(ge=1, le=100)


class ValidationResponse(BaseModel):
    rule_id: str
    valid: bool
    attendee_count: int


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/validate", response_model=ValidationResponse)
def validate(payload: EventPayload) -> ValidationResponse:
    return ValidationResponse(
        rule_id="R-EVT-001",
        valid=True,
        attendee_count=payload.attendee_count,
    )