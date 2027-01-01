# M2_05 — Catalogue standardisé des types d'unités et d'activités

## Distinction fondamentale
- **Unité de contenu** : transmet un savoir (statique ou visuel). Pas de validation de maîtrise directe, seulement un suivi de lecture/consultation.
- **Unité d'activité** : demande une action à l'apprenant (manipulation, calcul, code, réponse). Peut être évaluée pour calculer les **XP** et la **maîtrise réelle**.

---

## 1. Types d'unités de contenu

| Type | Objectif | Contenu attendu | Données d'affichage | Interactions |
|---|---|---|---|---|
| `text` | Expliquer un concept ou contextualiser | Markdown structuré, analogies, points d'attention | Titre, corps Markdown | Lecture, prise de notes |
| `definition` | Poser une définition scientifique exacte | Terme (FR + EN), énoncé formel, notations | Terme, définition, notations | Infobulle / glossaire |
| `property` | Énoncer un théorème ou une propriété | Énoncé, hypothèses, portée | Nom, énoncé, conditions | Lien vers `proof` |
| `formula` | Présenter une expression mathématique | Équation LaTeX + légende des symboles | LaTeX, dictionnaire des variables | Survol des symboles |
| `proof` | Justifier un résultat mathématique | Étapes de démonstration rigoureuses | Étapes numérotées, LaTeX | Déplier/replier par étape |
| `example` | Montrer une application pas-à-pas | Énoncé + résolution détaillée | Données, étapes, résultat | Révélation progressive |
| `code` | Illustrer l'implémentation Python | Snippet commenté en français + sortie attendue | Code, langage, sortie | Copier, exécuter dans le Labo |
| `visualization` | Faire voir un concept géométrique/stat | Graphique interactif ou statique (scree plot, cercle) | Spec graphique / données | Zoom, survol, filtres |

---

## 2. Types d'unités d'activité

| Type | Objectif | Contenu attendu | Données d'affichage | Interactions & Critères de validation |
|---|---|---|---|---|
| `simulation` | Expérimenter l'effet de paramètres | Contrôles (sliders, choix) + vue temps réel | Paramètres min/max/défaut, moteur | Manipulation libre ou guidée (validation : atteindre un état cible) |
| `quiz` | Vérifier la compréhension rapide | Question, choix multiples/uniques, explication | Énoncé, options, bonne(s) réponse(s) | Sélection + feedback immédiat (validation : score $\ge$ seuil) |
| `exercise` | Pratiquer un calcul ou du code | Consigne, données/squelette, indices progressifs | Énoncé, jeu de données, tests/réponse | Saisie numérique ou éditeur Python (validation : tolérance numérique ou tests unitaires) |
| `case_study` | Analyser un jeu de données réel | Contexte métier/scientifique, questions guidées | Dataset, consignes multi-étapes | Exploration dans le Laboratoire + réponses (validation : grille de critères) |
| `mission` | Résoudre un problème global (boss/quête) | Scénario RPG + objectif ouvert mobilisant plusieurs notions | Brief, contraintes, critères d'évaluation | Workflow complet Aventure ↔ Laboratoire (validation : soumission évaluée) |
