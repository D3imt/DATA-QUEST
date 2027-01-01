# M5_04 — Documentation technique et exemple d'utilisation

## Exemple d'utilisation depuis un script Python indépendant

```python
from pathlib import Path
from content_engine import ContentEngine

engine = ContentEngine(
    content_dir=Path("content/processed"),
    schema_dir=Path("content/schemas"),
    validate=True,
)

for world in engine.get_worlds():
    print(world["id"], world["title_fr"])

lesson_content = engine.get_lesson_content("L-07-01-01")
for item in lesson_content.items:
    print(item.id, item.type, item.title_fr)
```
