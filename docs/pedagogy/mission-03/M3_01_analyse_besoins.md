# M3_01 — Analyse des besoins et choix de conception

## 1. Objectif
Définir les contrats de données JSON (Draft 2020-12) pour représenter la hiérarchie pédagogique de DATA QUEST (`Monde → Chapitre → Leçon → Unité → Activité`) sans coupler les contenus au moteur de jeu (XP, badges, RPG).

## 2. Choix de conception retenus
- **Dialecte JSON Schema Draft 2020-12** : standard moderne, supporté nativement par `jsonschema` (Python) et `ajv` (TypeScript/Node).
- **Identifiants normalisés par regex** : `W-01`..`W-10`, `CH-07-01`, `L-07-01-01`, `U-<THEME>-<NN>`, `A-<THEME>-<NN>`.
- **Référencement sans duplication** : les leçons ordonnent des `ref_id` dans `sequence[]` ; les prérequis utilisent `{target_id, relation_type}` (`required`, `useful`, `deepening`, `shared_foundations`, `transversal`).
- **Extensibilité** : `additionalProperties: true` au niveau racine et validation conditionnelle (`allOf` + `if/then`) sur `payload` selon le `type` de l'unité ou de l'activité.
- **Versionnement explicite** : champ `schema_version` (SemVer `X.Y.Z`) obligatoire sur chaque entité.
