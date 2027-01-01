# M6_03 — Contrats de l'API REST (`/api/v1`)

| Méthode & Route | Description | Réponse |
|---|---|---|
| `GET /health` | État de l'API | `{"status": "ok"}` |
| `GET /api/v1/worlds` | Liste des mondes | `list[WorldResponse]` |
| `GET /api/v1/worlds/{world_id}` | Détail d'un monde | `WorldResponse` / `404` |
| `GET /api/v1/worlds/{world_id}/chapters` | Chapitres d'un monde | `list[ChapterResponse]` / `404` |
| `GET /api/v1/chapters/{chapter_id}` | Détail d'un chapitre | `ChapterResponse` / `404` |
| `GET /api/v1/chapters/{chapter_id}/lessons` | Leçons d'un chapitre | `list[LessonResponse]` / `404` |
| `GET /api/v1/lessons/{lesson_id}` | Détail d'une leçon | `LessonResponse` / `404` |
| `GET /api/v1/lessons/{lesson_id}/content` | Contenu ordonné d'une leçon | `LessonContentResponse` / `404` |
| `GET /api/v1/units/{unit_id}` | Détail d'une unité | `UnitResponse` / `404` |
| `GET /api/v1/units/{unit_id}/prerequisites` | Prérequis d'une unité | `list[dict]` / `404` |
| `GET /api/v1/units/{unit_id}/sources` | Sources d'une unité | `list[SourceResponse]` / `404` |
| `GET /api/v1/activities/{activity_id}` | Détail d'une activité | `ActivityResponse` / `404` |

## Lancement local
```bash
.venv/bin/uvicorn src.api.main:app --reload
```
