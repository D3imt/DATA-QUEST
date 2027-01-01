"""Endpoints REST pour les leçons et leur contenu ordonné."""

from dataclasses import asdict
from fastapi import APIRouter, Depends
from content_engine import ContentEngine, NormalizedUnit
from ..dependencies import get_content_engine
from ..schemas import ErrorResponse, LessonContentResponse, LessonResponse

router = APIRouter(prefix="/lessons", tags=["Lessons"])


@router.get(
    "/{lesson_id}",
    response_model=LessonResponse,
    responses={404: {"model": ErrorResponse}},
    summary="Récupérer une leçon par ID",
)
def get_lesson(lesson_id: str, engine: ContentEngine = Depends(get_content_engine)):
    return engine.get_lesson(lesson_id)


@router.get(
    "/{lesson_id}/content",
    response_model=LessonContentResponse,
    responses={404: {"model": ErrorResponse}},
    summary="Récupérer le contenu ordonné d'une leçon",
)
def get_lesson_content(lesson_id: str, engine: ContentEngine = Depends(get_content_engine)):
    lc = engine.get_lesson_content(lesson_id)
    items = [
        {"kind": "unit" if isinstance(item, NormalizedUnit) else "activity", "data": asdict(item)}
        for item in lc.items
    ]
    return {"lesson": lc.lesson, "items": items}
