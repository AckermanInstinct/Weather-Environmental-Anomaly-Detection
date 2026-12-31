from sqlalchemy import create_engine, text

from app.core.config import settings


def check_database() -> bool:
    """Run a tiny query to confirm the database is reachable."""
    if not settings.database_url:
        raise RuntimeError("DATABASE_URL is not set")
    engine = create_engine(settings.database_url, pool_pre_ping=True, connect_args={"connect_timeout": 15})
    with engine.connect() as connection:
        return connection.execute(text("SELECT 1")).scalar() == 1
