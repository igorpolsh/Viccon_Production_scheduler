from pathlib import Path


class Settings:
    app_name: str = "Viccon Production Scheduler"
    database_url: str = f"sqlite:///{Path(__file__).resolve().parents[2] / 'scheduler.db'}"


settings = Settings()
