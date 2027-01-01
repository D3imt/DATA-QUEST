# M2_06 — Modèle pédagogique conceptuel générique

Ce modèle conceptuel décrit les entités nécessaires pour représenter n'importe quel cours de DATA QUEST, indépendamment de la technologie (JSON, PostgreSQL, TypeScript, Python).

```mermaid
erDiagram
    WORLD ||--o{ CHAPTER : "contient"
    CHAPTER ||--o{ LESSON : "contient"
    LESSON ||--o{ LESSON_UNIT : "ordonne"
    UNIT ||--o{ LESSON_UNIT : "est référencée dans"
    UNIT }o--o{ CONCEPT : "enseigne / évalue"
    CONCEPT }o--o{ CONCEPT : "prérequis (DAG)"
    UNIT }o--o{ SOURCE_REF : "provient de"
    UNIT ||--o{ EXTERNAL_RESOURCE : "associe"
    USER ||--o{ USER_PROGRESS : "suit"
    USER_PROGRESS }o--|| UNIT : "porte sur"
    USER ||--o{ CONCEPT_MASTERY : "possède"
    CONCEPT_MASTERY }o--|| CONCEPT : "mesure"
```

## Description des entités principales
1. **`WORLD` / `CHAPTER` / `LESSON`** : portent `id` unique, `slug`, `title_fr`, `title_en`, `order`, `objectives[]`, `coverage_status` (`documented`, `partial`, `undocumented`).
2. **`UNIT`** : brique atomique (`id`, `type` issu du catalogue `M2_05`, `category` `content | activity`, `difficulty` 1..3, `payload` spécifique au type, `estimated_minutes`).
3. **`CONCEPT`** : notion du référentiel (`id` ex. `AD-ACP-01`, `name_fr`, `name_en`, `prerequisites[]` typés selon `M2_02`).
4. **`SOURCE_REF`** : traçabilité exacte (`document_name`, `page_or_slide`, `section`).
5. **`USER_PROGRESS` & `CONCEPT_MASTERY`** : séparent l'activité (**XP**, statut `completed`) de la **maîtrise réelle** (`mastery_score` 0..100, `last_practiced_at` pour la répétition espacée).
