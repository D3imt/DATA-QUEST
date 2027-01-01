# M3_05 — Rapport de validation sur le chapitre pilote ACP

## 1. Tests exécutés (7/7 réussis)
- **4 cas valides** (basés sur `M2_07_chapitre_pilote_ACP.md`) :
  - `world.schema.json` (`W-07`) : **PASS** (0 erreur)
  - `lesson.schema.json` (`L-07-01-01` avec prérequis `U-GEO-01` et séquence `U-ACP-01`, `A-ACP-01`) : **PASS** (0 erreur)
  - `unit.schema.json` (`U-ACP-03`, type `formula` avec LaTeX et symboles) : **PASS** (0 erreur)
  - `activity.schema.json` (`A-ACP-06`, type `mission` sur `TP1`) : **PASS** (0 erreur)
- **3 cas invalides** :
  - `unit.schema.json` avec ID `BAD-ID` et champs manquants : **PASS** (rejeté avec 5 erreurs)
  - `unit.schema.json` avec type `unknown_type` : **PASS** (rejeté avec 1 erreur)
  - `activity.schema.json` de type `quiz` sans `questions` : **PASS** (rejeté avec 1 erreur)

## 2. Limites actuelles et recommandations pour la Mission 04
- **Unicité globale des IDs et intégrité référentielle** : JSON Schema valide un fichier à la fois ; un script de validation inter-fichiers (vérifiant que chaque `ref_id` existe réellement) sera utile lors de la production des contenus de la Mission 04.
- **Recommandation Mission 04** : produire les fichiers JSON du chapitre pilote ACP dans `content/processed/unsupervised-learning/pca/` et rédiger les corrigés manquants des exercices de `02-acp.pdf` et du `TP1`.
