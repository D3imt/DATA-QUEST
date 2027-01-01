"""Chargement des fichiers JSON depuis content/processed/."""

import json
from pathlib import Path
from typing import Any
from .exceptions import ContentLoadError

ENTITY_FOLDERS = ("worlds", "chapters", "lessons", "units", "activities")


class ContentLoader:
    """Charge les fichiers JSON pédagogiques avec mise en cache par chemin."""

    def __init__(self, content_dir: Path) -> None:
        self.content_dir = content_dir
        self._cache: dict[Path, dict[str, Any]] = {}

    def load_file(self, file_path: Path) -> dict[str, Any]:
        """Charge et parse un fichier JSON individuel."""
        if not file_path.exists():
            raise ContentLoadError(f"Fichier introuvable : {file_path}")
        if file_path in self._cache:
            return self._cache[file_path]
        try:
            data = json.loads(file_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ContentLoadError(f"JSON mal formé dans {file_path.name} : {exc}") from exc
        if not isinstance(data, dict):
            raise ContentLoadError(f"Structure inattendue (objet JSON attendu) dans {file_path.name}")
        self._cache[file_path] = data
        return data

    def load_all(self) -> dict[str, list[dict[str, Any]]]:
        """Parcourt tous les répertoires d'entités et retourne les données groupées par type."""
        if not self.content_dir.exists():
            raise ContentLoadError(f"Répertoire de contenus introuvable : {self.content_dir}")

        loaded: dict[str, list[dict[str, Any]]] = {folder: [] for folder in ENTITY_FOLDERS}
        for folder in ENTITY_FOLDERS:
            folder_path = self.content_dir / folder
            if not folder_path.exists():
                continue
            for file_path in sorted(folder_path.glob("*.json")):
                loaded[folder].append(self.load_file(file_path))
        return loaded
