# M3_02 — Architecture générale des schémas

Six schémas ont été créés dans `content/schemas/` :
1. `source.schema.json` : traçabilité vers les PDFs originaux (`document`, `page_or_slide`, `section`, `language`).
2. `world.schema.json` : les 10 mondes de référence (`coverage_status`, `chapters[]`).
3. `chapter.schema.json` : chapitres d'un monde (`world_id`, `lessons[]`, `sources[]`).
4. `lesson.schema.json` : leçons ordonnant `sequence[]` (`unit` / `activity`) et `prerequisites[]` typés.
5. `unit.schema.json` : contenus atomiques (`text`, `definition`, `property`, `formula`, `proof`, `example`, `code`, `visualization`).
6. `activity.schema.json` : activités interactives/évaluatives (`simulation`, `quiz`, `exercise`, `case_study`, `mission`).
