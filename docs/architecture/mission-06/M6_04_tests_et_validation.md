# M6_04 — Rapport des tests et de validation

**Commande :** `.venv/bin/python -m unittest discover -s tests -v && .venv/bin/python tools/validation/validator.py`

- **Tests API (`tests/test_api.py`)** : **6/6 réussis** (health, `/docs`, `/redoc`, `/openapi.json`, mondes, chapitres, leçons, contenu ordonné, unités, prérequis, sources, activités, erreur `404 RESOURCE_NOT_FOUND`).
- **Tests moteur (`tests/test_content_engine.py`)** : **7/7 réussis**.
- **Validateur global (`tools/validation/validator.py`)** : **0 erreur**.
