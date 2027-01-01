# M5_01 — Analyse des besoins du moteur de contenu pédagogique

Le moteur `content_engine` constitue la couche d'accès et d'interprétation entre `content/processed/` et les futures interfaces (web, mobile, PWA).
- **Indépendance des contenus** : aucune donnée ACP codée en dur.
- **Indépendance de l'UI** : aucune dépendance à React, FastAPI ou une bibliothèque graphique.
- **Indépendance RPG** : aucune gestion d'XP, badges ou niveaux.
- **Réutilisation de la validation** : s'appuie directement sur `tools/validation/validator.py` et les schémas JSON v1.1.0.
