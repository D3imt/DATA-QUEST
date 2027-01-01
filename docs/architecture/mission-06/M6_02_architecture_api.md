# M6_02 — Architecture de l'API REST (`src/api/`)

```
Frontend React (futur) -> API REST FastAPI (src/api/) -> ContentEngine (src/content_engine/) -> JSON (content/processed/)
```

- `config.py` : chemins et métadonnées OpenAPI (`/api/v1`).
- `dependencies.py` : injection d'une instance unique partagée (`@lru_cache(maxsize=1)`) de `ContentEngine`.
- `exceptions.py` : correspondance exceptions moteur $\to$ HTTP (`404`, `422`, `500`, `503`) au format `{"error": {"code", "message"}}`.
- `schemas/` : modèles Pydantic v2 (`WorldResponse`, `ChapterResponse`, `LessonResponse`, `UnitResponse`, `ActivityResponse`, `LessonContentResponse`).
- `routers/` : `health.py`, `worlds.py`, `chapters.py`, `lessons.py`, `units.py`, `activities.py`.
- `main.py` : création de l'app FastAPI (`/docs`, `/redoc`, `/openapi.json`).
