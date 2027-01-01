# M3_03 — Documentation détaillée des schémas

- **`source.schema.json`** : requis `document`, `language` (`fr|en`). Optionnels : `page_or_slide`, `section`, `authors`.
- **`world.schema.json`** : requis `schema_version`, `id` (`^W-[0-9]{2}$`), `slug`, `title_fr`, `title_en`, `order` (1..10), `coverage_status`, `chapters[]` (`uniqueItems: true`).
- **`chapter.schema.json`** : requis `schema_version`, `id` (`^CH-[0-9]{2}-[0-9]{2}$`), `world_id`, `slug`, `title_fr`, `order`, `objectives[]`, `lessons[]`.
- **`lesson.schema.json`** : requis `schema_version`, `id` (`^L-[0-9]{2}-[0-9]{2}-[0-9]{2}$`), `chapter_id`, `title_fr`, `order`, `objectives[]`, `sequence[]` (`{kind, ref_id}`).
- **`unit.schema.json`** : requis `schema_version`, `id` (`^U-[A-Z0-9]+-[0-9]{2,}$`), `type`, `title_fr`, `objectives[]`, `sources[]`, `payload`. Validation conditionnelle sur `formula` (`latex`, `symbols`), `code` (`language`, `source_code`), `proof` (`steps[]`).
- **`activity.schema.json`** : requis `schema_version`, `id` (`^A-[A-Z0-9]+-[0-9]{2,}$`), `type`, `title_fr`, `difficulty` (1..3), `objectives[]`, `sources[]`, `payload`. Validation conditionnelle sur `quiz` (`questions[]`), `mission` (`brief`, `evaluation_criteria[]`).
