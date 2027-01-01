"""Résolution de la hiérarchie pédagogique, des séquences et des prérequis."""

from typing import Any
from .exceptions import EntityNotFoundError, UnresolvedReferenceError
from .interpreter import ContentInterpreter
from .models import LessonContent, NormalizedActivity, NormalizedUnit
from .registry import ContentRegistry


class ContentResolver:
    """Reconstruit la hiérarchie Monde -> Chapitre -> Leçon -> Unité/Activité."""

    def __init__(self, registry: ContentRegistry, interpreter: ContentInterpreter) -> None:
        self.registry = registry
        self.interpreter = interpreter

    def get_chapters(self, world_id: str) -> list[dict[str, Any]]:
        world = self.registry.get_world(world_id)
        chapters = []
        for ch_id in world.get("chapters", []):
            try:
                chapters.append(self.registry.get_chapter(ch_id))
            except EntityNotFoundError as exc:
                raise UnresolvedReferenceError(f"Chapitre '{ch_id}' référencé par '{world_id}' introuvable") from exc
        return sorted(chapters, key=lambda c: c.get("order", 0))

    def get_lessons(self, chapter_id: str) -> list[dict[str, Any]]:
        chapter = self.registry.get_chapter(chapter_id)
        lessons = []
        for l_id in chapter.get("lessons", []):
            try:
                lessons.append(self.registry.get_lesson(l_id))
            except EntityNotFoundError as exc:
                raise UnresolvedReferenceError(f"Leçon '{l_id}' référencée par '{chapter_id}' introuvable") from exc
        return sorted(lessons, key=lambda l: l.get("order", 0))

    def get_lesson_content(self, lesson_id: str) -> LessonContent:
        lesson = self.registry.get_lesson(lesson_id)
        items: list[NormalizedUnit | NormalizedActivity] = []
        for entry in lesson.get("sequence", []):
            kind = entry.get("kind")
            ref_id = entry.get("ref_id")
            try:
                if kind == "unit":
                    items.append(self.interpreter.interpret_unit(self.registry.get_unit(ref_id)))
                elif kind == "activity":
                    items.append(self.interpreter.interpret_activity(self.registry.get_activity(ref_id)))
                else:
                    raise UnresolvedReferenceError(f"Type de séquence inconnu '{kind}' dans '{lesson_id}'")
            except EntityNotFoundError as exc:
                raise UnresolvedReferenceError(f"Référence '{ref_id}' introuvable dans '{lesson_id}'") from exc
        return LessonContent(lesson=lesson, items=items)

    def get_unit_prerequisites(self, unit_id: str) -> list[dict[str, Any]]:
        unit = self.registry.get_unit(unit_id)
        resolved = []
        for dep in unit.get("dependencies", []):
            target_id = dep["target_id"]
            try:
                target = self.registry.get_unit(target_id)
            except EntityNotFoundError as exc:
                raise UnresolvedReferenceError(f"Prérequis '{target_id}' de '{unit_id}' introuvable") from exc
            resolved.append({"relation_type": dep["relation_type"], "unit": target})
        return resolved

    def get_unit_sources(self, unit_id: str) -> list[dict[str, Any]]:
        unit = self.registry.get_unit(unit_id)
        return unit.get("sources", [])
