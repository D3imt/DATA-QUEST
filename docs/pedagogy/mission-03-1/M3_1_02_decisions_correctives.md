# M3_1_02 — Décisions correctives (v1.1.0)

1. **Extensibilité contrôlée** : passage à `additionalProperties: false` au niveau racine des 6 schémas, avec ajout d'un champ optionnel `extensions` (`type: "object"`) pour accueillir des métadonnées futures sans casser la validation stricte. Les `payload` restent ouverts aux propriétés spécifiques non listées.
2. **Versionnement dual** :
   - `schema_version` (`X.Y.Z`) : version du contrat JSON Schema (ajouté aussi en optionnel sur `source.schema.json`).
   - `content_version` (`X.Y.Z`) : version du contenu pédagogique lui-même (optionnel sur `world`, `chapter`, `lesson`, `unit`, `activity`).
3. **Couverture complète des types** :
   - `unit.schema.json` : contraintes minimales sur les **8 types** (`text`, `definition`, `property`, `formula`, `proof`, `example`, `code`, `visualization`).
   - `activity.schema.json` : contraintes minimales sur les **5 types** (`simulation`, `quiz`, `exercise`, `case_study`, `mission`).
4. **Sécurisation des quiz** : `correct_indices` impose `minItems: 1`, `uniqueItems: true`, `minimum: 0`.
