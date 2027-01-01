# M3_1_06 — Rapport final de la Mission 03.1

Les 6 schémas JSON de `content/schemas/` ont été renforcés (v1.1.0) et les versions v1.0.0 ont été archivées dans `content/schemas/archive/v1.0.0/`.

## Limites connues qui subsistent
1. La borne supérieure `correct_indices[i] < len(options)` ne peut pas être exprimée en JSON Schema pur : elle est déléguée au futur validateur global (`M3_1_05`).
2. L'unicité globale des identifiants et l'absence de cycles dans le DAG des prérequis relèvent également du validateur inter-fichiers.

La base contractuelle est désormais prête pour la **Mission 04** (production des contenus JSON du chapitre pilote ACP).
