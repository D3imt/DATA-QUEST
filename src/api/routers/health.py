"""Endpoint de santé de l'API."""

from fastapi import APIRouter

router = APIRouter(tags=["Health"])


@router.get("/health", summary="Vérifier l'état de l'API")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
