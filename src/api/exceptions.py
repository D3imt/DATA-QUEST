"""Gestion centralisée des exceptions HTTP pour l'API DATA QUEST."""

import logging
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from content_engine import (
    ContentEngineError,
    ContentValidationError,
    EntityNotFoundError,
    UnresolvedReferenceError,
    UnsupportedContentTypeError,
)

logger = logging.getLogger(__name__)


def _error_response(status_code: int, code: str, message: str) -> JSONResponse:
    return JSONResponse(status_code=status_code, content={"error": {"code": code, "message": message}})


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(EntityNotFoundError)
    async def not_found_handler(_: Request, exc: EntityNotFoundError) -> JSONResponse:
        return _error_response(404, "RESOURCE_NOT_FOUND", str(exc))

    @app.exception_handler(UnresolvedReferenceError)
    async def unresolved_ref_handler(_: Request, exc: UnresolvedReferenceError) -> JSONResponse:
        logger.error("Référence non résolue : %s", exc)
        return _error_response(500, "UNRESOLVED_REFERENCE", "Erreur de cohérence interne des contenus.")

    @app.exception_handler(UnsupportedContentTypeError)
    async def unsupported_type_handler(_: Request, exc: UnsupportedContentTypeError) -> JSONResponse:
        logger.error("Type non pris en charge : %s", exc)
        return _error_response(422, "UNSUPPORTED_CONTENT_TYPE", str(exc))

    @app.exception_handler(ContentValidationError)
    async def validation_error_handler(_: Request, exc: ContentValidationError) -> JSONResponse:
        logger.error("Validation échouée : %s", exc)
        return _error_response(503, "CONTENT_UNAVAILABLE", "Les contenus pédagogiques sont temporairement indisponibles.")

    @app.exception_handler(ContentEngineError)
    async def engine_error_handler(_: Request, exc: ContentEngineError) -> JSONResponse:
        logger.exception("Erreur moteur inattendue : %s", exc)
        return _error_response(500, "INTERNAL_ENGINE_ERROR", "Erreur interne du moteur pédagogique.")
