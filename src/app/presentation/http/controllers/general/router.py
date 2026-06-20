from fastapi import APIRouter, Depends

from app.setup.config import AppConfig, get_settings
from app.presentation.http.controllers.general.health import HealthResponse

GENERAL_TAG = "General"
router = APIRouter(tags=[GENERAL_TAG])


@router.get(
    "/healthz",
    response_model=HealthResponse,
    summary="Health check",
    tags=[GENERAL_TAG],
)
async def healthz(settings: AppConfig = Depends(get_settings)) -> HealthResponse:
    return HealthResponse(app_name=settings.app.title)
