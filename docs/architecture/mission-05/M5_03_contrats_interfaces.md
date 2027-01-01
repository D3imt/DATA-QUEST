# M5_03 — Contrats d'interfaces publiques (`ContentEngine`)

| Méthode | Paramètres | Retour | Erreurs possibles |
|---|---|---|---|
| `get_worlds()` | — | `list[dict]` triée par `order` | — |
| `get_world(world_id)` | `str` | `dict` | `EntityNotFoundError` |
| `get_chapters(world_id)` | `str` | `list[dict]` triée par `order` | `EntityNotFoundError`, `UnresolvedReferenceError` |
| `get_chapter(chapter_id)` | `str` | `dict` | `EntityNotFoundError` |
| `get_lessons(chapter_id)` | `str` | `list[dict]` triée par `order` | `EntityNotFoundError`, `UnresolvedReferenceError` |
| `get_lesson(lesson_id)` | `str` | `dict` | `EntityNotFoundError` |
| `get_unit(unit_id)` | `str` | `NormalizedUnit` | `EntityNotFoundError`, `UnsupportedContentTypeError` |
| `get_activity(activity_id)` | `str` | `NormalizedActivity` | `EntityNotFoundError`, `UnsupportedContentTypeError` |
| `get_lesson_content(lesson_id)` | `str` | `LessonContent` | `EntityNotFoundError`, `UnresolvedReferenceError` |
| `get_unit_prerequisites(unit_id)` | `str` | `list[dict]` | `EntityNotFoundError`, `UnresolvedReferenceError` |
| `get_unit_sources(unit_id)` | `str` | `list[dict]` | `EntityNotFoundError` |
