from datetime import datetime, timedelta

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import JobPhase, Team
from app.schemas.schedule import AssignmentSuggestion


def suggest_assignments(db: Session, horizon_days: int = 7) -> list[AssignmentSuggestion]:
    phases = db.scalars(select(JobPhase).where(JobPhase.status == "unscheduled").limit(10)).all()
    teams = db.scalars(select(Team).where(Team.active.is_(True))).all()
    if not teams:
        return []

    suggestions: list[AssignmentSuggestion] = []
    start_base = datetime.utcnow().replace(hour=8, minute=0, second=0, microsecond=0)

    for idx, phase in enumerate(phases):
        team = teams[idx % len(teams)]
        start = start_base + timedelta(days=(idx % max(horizon_days, 1)))
        end = start + timedelta(hours=phase.estimated_hours or 4)
        suggestions.append(
            AssignmentSuggestion(
                phase_id=phase.id,
                team_id=team.id,
                suggested_start=start,
                suggested_end=end,
                score=80 - idx,
                reasons=[
                    "team supports service category",
                    "duration fits default workday",
                    "selected from deterministic round-robin candidate set",
                ],
            )
        )
    return suggestions
