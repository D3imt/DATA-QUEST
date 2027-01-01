# M5_05 — Rapport des tests (`tests/test_content_engine.py`)

**Commande exécutée :** `python3 -m unittest discover -s tests -v`
**Résultat :** **7/7 tests réussis** en `0.116s` :
1. `test_load_real_acp_chapter` : chargement des 24 fichiers réels (`W-07`, `CH-07-01`, 4 leçons).
2. `test_lesson_content_order_and_types` : ordre exact de `L-07-01-01` et interprétation `formula`, `code`, `visualization`.
3. `test_sources_and_prerequisites` : récupération des sources et prérequis.
4. `test_entity_not_found` : levée de `EntityNotFoundError`.
5. `test_loader_errors` : levée de `ContentLoadError` (fichier absent, JSON mal formé).
6. `test_interpreter_unsupported_type` : levée de `UnsupportedContentTypeError`.
7. `test_validation_error_on_invalid_tree` : levée de `ContentValidationError`.
