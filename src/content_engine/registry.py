"""Indexation en mémoire des entités pédagogiques par identifiant."""

from typing import Any
from .exceptions import ContentValidationError, EntityNotFoundError


class ContentRegistry:
    """Registre central offrant un accès O(1) par ID pour chaque type d'entité."""

    def __init__(self) -> None:
        self.worlds: dict[str, dict[str, Any]] = {}
        self.chapters: dict[str, dict[str, Any]] = {}
        self.lessons: dict[str, dict[str, Any]] = {}
        self.units: dict[str, dict[str, Any]] = {}
        self.activities: dict[str, dict[str, Any]] = {}
        self._all_ids: set[str] = set()

    def register_all(self, loaded: dict[str, list[dict[str, Any]]]) -> None:
        """Indexe toutes les entités chargées et garantit l'unicité globale des IDs."""
        mapping = {
            "worlds": self.worlds,
            "chapters": self.chapters,
            "lessons": self.lessons,
            "units": self.units,
            "activities": self.activities,
        }
        for folder, items in loaded.items():
            target_dict = mapping[folder]
            for item in items:
                entity_id = item.get("id")
                if not entity_id:
                    raise ContentValidationError(f"Entité sans champ 'id' dans '{folder}'")
                if entity_id in self._all_ids:
                    raise ContentValidationError(f"Identifiant dupliqué détecté : '{entity_id}'")
                self._all_ids.add(entity_id)
                target_dict[entity_id] = item

    def get_world(self, world_id: str) -> dict[str, Any]:
        if world_id not in self.worlds:
            raise EntityNotFoundError(f"Monde introuvable : '{world_id}'")
        return self.worlds[world_id]

    def get_chapter(self, chapter_id: str) -> dict[str, Any]:
        if chapter_id not in self.chapters:
            raise EntityNotFoundError(f"Chapitre introuvable : '{chapter_id}'")
        return self.chapters[chapter_id]

    def get_lesson(self, lesson_id: str) -> dict[str, Any]:
        if lesson_id not in self.lessons:
            raise EntityNotFoundError(f"Leçon introuvable : '{lesson_id}'")
        return self.lessons[lesson_id]

    def get_unit(self, unit_id: str) -> dict[str, Any]:
        if unit_id not in self.units:
            raise EntityNotFoundError(f"Unité introuvable : '{unit_id}'")
        return self.units[unit_id]

    def get_activity(self, activity_id: str) -> dict[str, Any]:
        if activity_id not in self.activities:
            raise EntityNotFoundError(f"Activité introuvable : '{activity_id}'")
        return self.activities[activity_id]
