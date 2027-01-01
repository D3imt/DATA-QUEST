"""Modèles de données normalisés, indépendants de toute UI ou mécanique RPG."""

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class NormalizedUnit:
    """Représentation normalisée d'une unité pédagogique de contenu."""

    id: str
    type: str
    title_fr: str
    objectives: list[str]
    sources: list[dict[str, Any]]
    content: dict[str, Any]
    title_en: str | None = None


@dataclass(frozen=True)
class NormalizedActivity:
    """Représentation normalisée d'une activité interactive ou évaluative."""

    id: str
    type: str
    title_fr: str
    difficulty: int
    objectives: list[str]
    sources: list[dict[str, Any]]
    activity_data: dict[str, Any]


@dataclass(frozen=True)
class LessonContent:
    """Contenu complet et ordonné d'une leçon."""

    lesson: dict[str, Any]
    items: list[NormalizedUnit | NormalizedActivity] = field(default_factory=list)
