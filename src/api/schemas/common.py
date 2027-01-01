"""Modèles Pydantic communs pour les réponses et erreurs API."""

from typing import Any
from pydantic import BaseModel


class ErrorDetail(BaseModel):
    code: str
    message: str


class ErrorResponse(BaseModel):
    error: ErrorDetail


class SourceResponse(BaseModel):
    document: str
    page_or_slide: str | None = None
    section: str | None = None
    authors: list[str] | None = None
    language: str


class WorldResponse(BaseModel):
    id: str
    slug: str
    title_fr: str
    title_en: str
    order: int
    coverage_status: str
    description_fr: str | None = None
    chapters: list[str]


class ChapterResponse(BaseModel):
    id: str
    world_id: str
    slug: str
    title_fr: str
    title_en: str | None = None
    order: int
    objectives: list[str]
    lessons: list[str]
    sources: list[SourceResponse] | None = None


class LessonResponse(BaseModel):
    id: str
    chapter_id: str
    title_fr: str
    title_en: str | None = None
    order: int
    estimated_minutes: int | None = None
    objectives: list[str]
    prerequisites: list[dict[str, Any]] | None = None
    sequence: list[dict[str, str]]


class UnitResponse(BaseModel):
    id: str
    type: str
    title_fr: str
    title_en: str | None = None
    objectives: list[str]
    sources: list[SourceResponse]
    content: dict[str, Any]


class ActivityResponse(BaseModel):
    id: str
    type: str
    title_fr: str
    difficulty: int
    objectives: list[str]
    sources: list[SourceResponse]
    activity_data: dict[str, Any]


class LessonContentItem(BaseModel):
    kind: str
    data: UnitResponse | ActivityResponse


class LessonContentResponse(BaseModel):
    lesson: LessonResponse
    items: list[LessonContentItem]
