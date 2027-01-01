"""Endpoints REST pour les activités."""

from dataclasses import asdict
from fastapi import APIRouter, Depends
from content_engine import ContentEngine
from ..dependencies import get_content_engine
from ..schemas import ActivityResponse, ErrorResponse

router = APIRouter(prefix="/activities", tags=["Activities"])


@router.get(
    "/{activity_id}",
    response_model=ActivityResponse,
    responses={404: {"model": ErrorResponse}},
    summary="Récupérer une activité par ID",
)
def get_activity(activity_id: str, engine: ContentEngine = Depends(get_content_engine)):
    return asdict(engine.get_activity(activity_id))
