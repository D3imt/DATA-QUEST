# M3_1_05 — Spécification du futur validateur inter-fichiers

## 1. Partage des responsabilités
- **JSON Schema (v1.1.0)** : valide la structure syntaxique, les types, les formats et les contraintes *intra-fichier*.
- **Validateur global (futur script Python)** : vérifie la cohérence *inter-fichiers* et les règles métier transversales.

## 2. Contrôles du futur validateur global
1. **Unicité globale des IDs** : aucun doublon d'ID (`W-*`, `CH-*`, `L-*`, `U-*`, `A-*`) sur l'ensemble de `content/processed/`.
2. **Existence des références** : chaque `ref_id` dans `lesson.sequence[]`, chaque `target_id` dans `prerequisites[]`/`dependencies[]`, et chaque `chapters[]`/`lessons[]` pointe vers un fichier existant.
3. **Cohérence hiérarchique** : `chapter.world_id` correspond au `world` parent ; `lesson.chapter_id` correspond au `chapter` parent.
4. **Détection de cycles (DAG)** : parcours en profondeur (DFS) sur les prérequis `required` pour garantir l'absence de cycle.
5. **Contrôle métier des quiz** : vérifier que chaque entier `i` dans `correct_indices` satisfait `0 <= i < len(options)` (impossible nativement en JSON Schema Draft 2020-12).
6. **Vérification des sources** : vérifier que les fichiers cités dans `source.document` existent bien dans `content/source-materials/`.
