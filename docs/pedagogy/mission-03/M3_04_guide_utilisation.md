# M3_04 — Guide d'utilisation et de validation

## 1. Validation automatique (Python)
Outil utilisé : `jsonschema` (`4.19.2`) avec `Draft202012Validator` et `referencing.Registry` pour résoudre les `$ref` locaux (`source.schema.json`).

```bash
python3 -c "import jsonschema; print(jsonschema.__version__)"
```

## 2. Règles de création des futurs contenus
1. Toujours renseigner `schema_version: "1.0.0"`.
2. Citer au moins une source dans `sources[]` (ex. `02-acp.pdf`, `p. 2-6`, `fr`).
3. Ne jamais dupliquer une unité déjà existante : la référencer par son `id` dans `sequence[]` ou `prerequisites[]`.
4. Ne jamais inclure de champs RPG (`xp`, `badges`, `level`) dans les fichiers de contenu.
