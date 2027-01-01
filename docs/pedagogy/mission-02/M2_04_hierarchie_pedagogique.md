# M2_04 — Normalisation de la hiérarchie pédagogique

La hiérarchie officielle de DATA QUEST comporte **5 niveaux** :

`Monde → Chapitre → Leçon → Unité pédagogique → Activité`

| Niveau | Rôle | Responsabilité principale | Exemple (Pilote ACP) |
|---|---|---|---|
| **1. Monde** | Grand domaine de connaissances | Regroupe des chapitres cohérents ; définit les grands prérequis inter-domaines et la progression macro. | Monde 7 : *Unsupervised Learning* |
| **2. Chapitre** | Thème structurant d'un monde | Couvre un sujet complet (théorie, maths, pratique, évaluation) ; correspond souvent à un cours ou module. | Chapitre 7.1 : *Analyse en Composantes Principales (ACP)* |
| **3. Leçon** | Objectif d'apprentissage précis | Unité autonome de 15 à 30 min avec un objectif clair et des prérequis identifiés. | Leçon 7.1.2 : *Interprétation ($\cos^2$, $CTR$, cercle des corrélations)* |
| **4. Unité pédagogique** | Plus petite brique de contenu identifiable | Chargée, affichée et réutilisée indépendamment (texte, définition, formule, preuve, exemple, code, visualisation). | Unité `U-ACP-04` : Formule de la contribution $CTR_k(i)$ |
| **5. Activité** | Action de l'apprenant | Permet de manipuler, appliquer ou vérifier une connaissance (QCM, exercice, simulation, mission). | Activité `A-ACP-04` : Calculer et interpréter $CTR_k(i)$ sur un tableau $3\times 2$ |

## Règles de modularité
- Une **Leçon** est une séquence ordonnée d'**Unités** et d'**Activités**, mais sa structure est **flexible** : on n'impose pas artificiellement une démonstration ou un bloc de code si le sujet ne s'y prête pas.
- Une **Unité pédagogique** peut être référencée par plusieurs leçons (réutilisabilité).
