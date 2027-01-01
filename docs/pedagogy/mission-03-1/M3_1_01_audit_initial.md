# M3_1_01 — Audit initial des schémas v1.0.0

L'audit des schémas issus de la Mission 03 (`content/schemas/archive/v1.0.0/`) a relevé 5 points faibles :
1. **`additionalProperties: true` au niveau racine** : laissait passer des fautes de frappe (ex. `titl_fr`) sans erreur de validation.
2. **Couverture incomplète des `payload`** : dans `unit.schema.json`, seuls `formula`, `code` et `proof` étaient contraints ; dans `activity.schema.json`, seuls `quiz` et `mission` l'étaient.
3. **Quiz non sécurisé** : `correct_indices` autorisait les doublons (`[0, 0]`).
4. **Versionnement ambigu** : seul `schema_version` existait, sans distinction avec la version du contenu pédagogique (`content_version`), et `source.schema.json` n'était pas versionné.
5. **Absence de spécification inter-fichiers** : l'unicité globale des IDs et la détection de cycles dans les prérequis n'étaient pas encore formalisées.
