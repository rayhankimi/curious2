from contextlib import asynccontextmanager

from fastapi import FastAPI
from starlette.middleware.gzip import GZipMiddleware

from app.infrastructure.database.postgres import PostgresDB
from app.setup.config import AppConfig, get_settings
from app.presentation.http.controllers.general.router import router as general_router


def create_app(settings: AppConfig | None = None) -> FastAPI:
    resolved_settings = settings or get_settings()
    db = PostgresDB(
        uri=resolved_settings.db.uri,
        echo=resolved_settings.db.echo,
    )

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        await db.connect()
        try:
            yield
        finally:
            await db.disconnect()

    app = FastAPI(
        title=resolved_settings.app.title,
        version=resolved_settings.app.version,
        lifespan=lifespan,
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
    )

    app.add_middleware(GZipMiddleware, minimum_size=1024)
    app.include_router(general_router)

    return app
