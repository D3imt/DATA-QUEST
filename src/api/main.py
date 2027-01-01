"""Point d'entrée de l'application FastAPI DATA QUEST."""

import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from .config import API_DESCRIPTION, API_PREFIX, API_TITLE, API_VERSION
from .exceptions import register_exception_handlers
from .routers import activities, chapters, health, lessons, units, worlds


def create_app() -> FastAPI:
    app = FastAPI(
        title=API_TITLE,
        description=API_DESCRIPTION,
        version=API_VERSION,
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
    )
    register_exception_handlers(app)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["GET"],
        allow_headers=["*"],
    )
    app.include_router(health.router)
    for r in (worlds.router, chapters.router, lessons.router, units.router, activities.router):
        app.include_router(r, prefix=API_PREFIX)
    return app


app = create_app()
