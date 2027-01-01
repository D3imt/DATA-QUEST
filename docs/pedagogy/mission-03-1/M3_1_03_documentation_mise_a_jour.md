# M3_1_03 — Documentation mise à jour des schémas (v1.1.0)

- **`source.schema.json`** : `additionalProperties: false`, `schema_version` optionnel, `extensions` optionnel.
- **`world.schema.json` / `chapter.schema.json` / `lesson.schema.json`** : `additionalProperties: false`, `content_version` et `extensions` optionnels.
- **`unit.schema.json`** : `payload` validé pour les 8 types : `text` (`markdown`), `definition` (`term_fr`, `statement`), `property` (`statement`), `formula` (`latex`, `symbols`), `proof` (`steps`), `example` (`problem`, `solution_steps`), `code` (`language`, `source_code`), `visualization` (`chart_type`, `caption`).
- **`activity.schema.json`** : `payload` validé pour les 5 types : `simulation` (`instructions`, `parameters`), `quiz` (`questions` avec `correct_indices` uniques $\ge 0$), `exercise` (`prompt`, `validation_mode`), `case_study` (`context`, `dataset_ref`, `tasks`), `mission` (`brief`, `evaluation_criteria`).
