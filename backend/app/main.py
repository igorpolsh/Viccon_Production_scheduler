from fastapi import FastAPI

from app.api.routes import router
from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.services.seed import seed_defaults

app = FastAPI(title="Viccon Production Scheduler")
app.include_router(router, prefix="/api")


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_defaults(db)
    finally:
        db.close()
