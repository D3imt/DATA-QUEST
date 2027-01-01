"""Endpoints REST pour les mondes."""

from fastapi import APIRouter, Depends
from content_engine import ContentEngine
from ..dependencies import get_content_engine
from ..schemas import ChapterResponse, ErrorResponse, WorldResponse

router = APIRouter(prefix="/worlds", tags=["Worlds"])


@router.get("", response_model=list[WorldResponse], summary="Lister les mondes disponibles")
def list_worlds(engine: ContentEngine = Depends(get_content_engine)):
    return engine.get_worlds()


@router.get(
    "/{world_id}",
    response_model=WorldResponse,
    responses={404: {"model": ErrorResponse}},
    summary="Récupérer un monde par ID",
)
def get_world(world_id: str, engine: ContentEngine = Depends(get_content_engine)):
    return engine.get_world(world_id)


@router.get(
    "/{world_id}/chapters",
    response_model=list[ChapterResponse],
    responses={404: {"model": ErrorResponse}},
    summary="Lister les chapitres d'un monde",
)
def list_world_chapters(world_id: str, engine: ContentEngine = Depends(get_content_engine)):
    return engine.get_chapters(world_id)
