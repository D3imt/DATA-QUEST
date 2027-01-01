# M3_1_04 — Tests et résultats

**Outil :** `jsonschema 4.19.2` (`Draft202012Validator` + `referencing.Registry`).
**Résultat global :** **14/14 tests réussis** (exécutés après la mise à jour v1.1.0).

- **10 cas valides** : `source`, `world` avec `extensions`, `chapter`, `unit` (`text`, `definition`, `visualization`), `activity` (`simulation`, `quiz`, `exercise`, `case_study`).
- **4 cas invalides rejetés comme attendu** :
  1. Propriété inconnue hors `extensions` (`world.schema.json`).
  2. Indice négatif (`-1`) dans `correct_indices` (`activity.schema.json`).
  3. Doublon (`[0, 0]`) dans `correct_indices` (`activity.schema.json`).
  4. Format de `schema_version` invalide (`v1` au lieu de `1.1.0`).
