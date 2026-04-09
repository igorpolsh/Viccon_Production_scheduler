from datetime import datetime

from pydantic import BaseModel


class AssignmentSuggestion(BaseModel):
    phase_id: int
    team_id: int
    suggested_start: datetime
    suggested_end: datetime
    score: float
    reasons: list[str]
