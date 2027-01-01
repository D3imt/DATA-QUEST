"""Endpoints REST pour les chapitres."""

from fastapi import APIRouter, Depends
from content_engine import ContentEngine
from ..dependencies import get_content_engine
from ..schemas import ChapterResponse, ErrorResponse, LessonResponse

router = APIRouter(prefix="/chapters", tags=["Chapters"])


@router.get(
    "/{chapter_id}",
    response_model=ChapterResponse,
    responses={404: {"model": ErrorResponse}},
    summary="Récupérer un chapitre par ID",
)
def get_chapter(chapter_id: str, engine: ContentEngine = Depends(get_content_engine)):
    return engine.get_chapter(chapter_id)


@router.get(
    "/{chapter_id}/lessons",
    response_model=list[LessonResponse],
    responses={404: {"model": ErrorResponse}},
    summary="Lister les leçons d'un chapitre",
)
def list_chapter_lessons(chapter_id: str, engine: ContentEngine = Depends(get_content_engine)):
    return engine.get_lessons(chapter_id)
