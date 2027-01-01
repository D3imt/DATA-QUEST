"""Injection de dépendance de l'instance partagée ContentEngine."""

from functools import lru_cache
from content_engine import ContentEngine
from .config import CONTENT_DIR, SCHEMA_DIR


@lru_cache(maxsize=1)
def get_content_engine() -> ContentEngine:
    """Retourne l'instance unique de ContentEngine (chargée une seule fois)."""
    return ContentEngine(content_dir=CONTENT_DIR, schema_dir=SCHEMA_DIR, validate=True)
