# M5_02 — Architecture du moteur (`src/content_engine/`)

```
ContentEngine (engine.py)
 ├── ContentLoader (loader.py)       -> Charge et met en cache les JSON
 ├── ContentRegistry (registry.py)   -> Indexe en O(1) par ID et garantit l'unicité
 ├── ContentInterpreter (interpreter.py) -> Normalise les 8 types d'unités et 5 d'activités
 └── ContentResolver (resolver.py)   -> Reconstruit Monde -> Chapitre -> Leçon -> Séquence
```

- `models.py` : dataclasses `NormalizedUnit`, `NormalizedActivity`, `LessonContent`.
- `exceptions.py` : `ContentLoadError`, `ContentValidationError`, `EntityNotFoundError`, `UnresolvedReferenceError`, `UnsupportedContentTypeError`.
