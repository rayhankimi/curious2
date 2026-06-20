from fastapi import FastAPI

from app.setup.app_factory import create_app


def build_app() -> FastAPI:
    return create_app()

app = build_app()