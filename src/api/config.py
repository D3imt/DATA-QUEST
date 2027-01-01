"""Configuration centralisée de l'API REST DATA QUEST."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
CONTENT_DIR = BASE_DIR / "content" / "processed"
SCHEMA_DIR = BASE_DIR / "content" / "schemas"

API_TITLE = "DATA QUEST — Content API"
API_DESCRIPTION = (
    "API REST exposant les contenus pédagogiques structurés de DATA QUEST "
    "(Mondes, Chapitres, Leçons, Unités et Activités) via ContentEngine."
)
API_VERSION = "1.0.0"
API_PREFIX = "/api/v1"
