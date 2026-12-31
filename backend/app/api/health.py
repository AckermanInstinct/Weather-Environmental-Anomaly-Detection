from fastapi import APIRouter, HTTPException

from app.core.database import check_database

router = APIRouter()


@router.get("/health")
def health_check() -> dict[str, str]:
    """Report that the API process is running."""
    return {"status": "ok"}


@router.get("/health/db")
def database_health() -> dict[str, str]:
    """Report whether the database is reachable."""
    try:
        check_database()
    except Exception:
        raise HTTPException(status_code=503, detail="Database unavailable")
    return {"status": "ok"}