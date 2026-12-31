import logging

from fastapi import FastAPI

from app.api.anomalies import router as anomalies_router
from app.api.health import router as health_router
from app.core.config import settings

logging.basicConfig(level=settings.log_level.upper())
logger = logging.getLogger(__name__)

app = FastAPI(title="Environmental Intelligence API")
app.include_router(health_router, prefix="/api/v1")
app.include_router(anomalies_router, prefix="/api/v1")
logger.info("Starting in %s mode", settings.app_env)