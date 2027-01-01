# M4_04 — Documentation du validateur inter-fichiers

**Emplacement :** `tools/validation/validator.py`
**Fonctions modulaires :**
1. `load_schemas()` : charge les 6 schémas Draft 2020-12 et le registre `$ref`.
2. `load_and_validate_files()` : valide chaque JSON individuellement et détecte les IDs dupliqués.
3. `check_references_and_hierarchy()` : vérifie l'existence des références, la cohérence `world_id`/`chapter_id` et les types `unit`/`activity` dans `sequence[]`.
4. `check_quiz_indices()` : vérifie `0 <= indice < len(options)`.
5. `check_prerequisite_cycles()` : détecte les cycles dans les prérequis `required` par DFS.

**Commande :** `python3 tools/validation/validator.py`
