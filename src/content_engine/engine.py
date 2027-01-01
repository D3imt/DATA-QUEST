"""Façade publique du moteur de contenu pédagogique DATA QUEST."""

import sys
from pathlib import Path
from typing import Any

from .exceptions import ContentValidationError
from .interpreter import ContentInterpreter
from .loader import ContentLoader
from .models import LessonContent, NormalizedActivity, NormalizedUnit
from .registry import ContentRegistry
from .resolver import ContentResolver


class ContentEngine:
    """Point d'entrée unique pour charger, valider et interroger les contenus."""

    def __init__(self, content_dir: Path, schema_dir: Path, validate: bool = True) -> None:
        self.content_dir = content_dir
        self.schema_dir = schema_dir
        if validate:
            self._run_validation()
        self._loader = ContentLoader(content_dir)
        self._registry = ContentRegistry()
        self._interpreter = ContentInterpreter()
        self._resolver = ContentResolver(self._registry, self._interpreter)

        loaded = self._loader.load_all()
        self._registry.register_all(loaded)

    def _run_validation(self) -> None:
        """Réutilise le validateur inter-fichiers de tools/validation/."""
        tools_val = Path(__file__).resolve().parents[2] / "tools" / "validation"
        if str(tools_val) not in sys.path:
            sys.path.insert(0, str(tools_val))
        from validator import validate_content_tree  # noqa: PLC0415

        errors = validate_content_tree(self.content_dir, self.schema_dir)
        if errors:
            raise ContentValidationError("Validation échouée :\n" + "\n".join(errors))

    def get_worlds(self) -> list[dict[str, Any]]:
        return sorted(self._registry.worlds.values(), key=lambda w: w.get("order", 0))

    def get_world(self, world_id: str) -> dict[str, Any]:
        return self._registry.get_world(world_id)

    def get_chapters(self, world_id: str) -> list[dict[str, Any]]:
        return self._resolver.get_chapters(world_id)

    def get_chapter(self, chapter_id: str) -> dict[str, Any]:
        return self._registry.get_chapter(chapter_id)

    def get_lessons(self, chapter_id: str) -> list[dict[str, Any]]:
        return self._resolver.get_lessons(chapter_id)

    def get_lesson(self, lesson_id: str) -> dict[str, Any]:
        return self._registry.get_lesson(lesson_id)

    def get_unit(self, unit_id: str) -> NormalizedUnit:
        return self._interpreter.interpret_unit(self._registry.get_unit(unit_id))

    def get_activity(self, activity_id: str) -> NormalizedActivity:
        return self._interpreter.interpret_activity(self._registry.get_activity(activity_id))

    def get_lesson_content(self, lesson_id: str) -> LessonContent:
        return self._resolver.get_lesson_content(lesson_id)

    def get_unit_prerequisites(self, unit_id: str) -> list[dict[str, Any]]:
        return self._resolver.get_unit_prerequisites(unit_id)

    def get_unit_sources(self, unit_id: str) -> list[dict[str, Any]]:
        return self._resolver.get_unit_sources(unit_id)
