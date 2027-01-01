# Livrable 1 — Inventaire documentaire

**Source auditée :** `/home/dimitri-joel/DATA/` (22 documents PDF, aucun fichier original modifié ou déplacé).

## 1. Corpus « Analyse des données » (`/home/dimitri-joel/DATA/Analyse des donnees/`)

Auteur principal : **Dr. Wilson Toussile** (ENSPY, octobre–novembre 2026).

| Fichier | Titre exact | Type | Pages | État | Observations / Doublons |
|---|---|---|---|---|---|
| `00-syllabus.pdf` | Analyse de Données - Syllabus / Data Science (30h) | Syllabus | 3 | Exploitable | Annonce 9 leçons (dont CAH et cas d'étude absents des fichiers). |
| `01-fondements-geometriques.pdf` | Leçon 1 : Fondements géométriques et boîte à outils matricielle | Cours + Python + Quiz + Exos + TP | 14 | Exploitable | Intègre la SVD (annoncée en L4 dans le syllabus). Solution TP absente. |
| `02-acp.pdf` | Leçon 2 : Analyse en Composantes Principales (ACP) | Cours + Python + Quiz + Exos + TP | 19 | Exploitable | Fusionne L2 et L3 du syllabus. Solution TP absente. |
| `03-svd-text-mining-lsa.pdf` | Leçon 3 : SVD et Text Mining — Analyse Sémantique Latente | Cours + Python + Quiz + Exos + TP | 30 | Exploitable | 1 coquille mineure de mise en page. Solution TP absente. |
| `05-kmeans.pdf` | Leçon 5 : Partitionnement par K-means | Cours + Exos + TP | 13 | Exploitable | Référence la CAH (Leçon 04 manquante). Pas de Quiz ni d'exemple Python résolu. |
| `poly.pdf` | Analyse Factorielle Discriminante (AFD) — Séance 03 | Polycopié de cours | 8 | Exploitable | Figure 1 absente à l'extraction texte. Complémentaire à `poly-2.pdf`. |
| `poly-1.pdf` | Formalisation de l'Analyse Discriminante & Théorie de la Décision Bayésienne | Polycopié de cours | 7 | Exploitable | Pose les bases de la règle de Bayes pour `poly-2.pdf`. |
| `poly-2.pdf` | Analyse Discriminante Linéaire & Quadratique (LDA & QDA) | Polycopié de cours | 11 | Partiellement exploitable (visuels) | Texte et formules intacts ; 4 figures absentes à l'extraction. |
| `td.pdf` | Travaux Dirigés : Analyse Factorielle Discriminante (AFD) | Fiche de TD (5 exos) | 3 | Exploitable | Correspond à `poly.pdf`. Sans corrigés complets (courte indication exo 0.5). |
| `td-1.pdf` | Travaux Dirigés : Pertes, Risque, Classifieur de Bayes & Estimation Honnête | Fiche de TD (4 exos) | 3 | Exploitable | Correspond à `poly-1.pdf`. Indications de solution présentes. |
| `td-2.pdf` | Travaux Dirigés : LDA & QDA | Fiche de TD (4 exos) | 4 | Partiellement exploitable | Correspond à `poly-2.pdf`. Symbole $\Sigma$ perdu à l'extraction dans l'exo 1.3 ; sans corrigés. |
| `tp.pdf` | TP : AFD, Implémentation From-Scratch & Diagnostics (`load_wine`) | Notebook TP corrigé | 8 | Exploitable | Code complet + assertions de test ; 3 courtes questions d'interprétation sans réponse. |

## 2. Corpus « Machine Learning » (`/home/dimitri-joel/DATA/Machine Learning/`)

Auteurs : **Louis Fippo Fitime** (cours, sept. 2026) ; **Louis Fippo Fitime, Claude Tinku & Kerolle Sonfack** (TPs, déc. 2026). Langue : **Anglais**. Manuel de référence : Zaki & Meira (2020).

| Fichier | Titre exact | Type | Pages | État | Observations |
|---|---|---|---|---|---|
| `ML_Ch01_Foundations.pdf` | Machine Learning — Ch. 1: Introduction and Foundations | Cours (slides Beamer) | 38 | Exploitable | Artefacts d'overlays Beamer. Notebook `ch01_foundations.ipynb` absent. |
| `ML_Ch02_EDA.pdf` | Machine Learning — Ch. 2: Exploratory Data Analysis | Cours (slides Beamer) | 42 | Exploitable | Artefacts d'overlays. Notebook `ch02_eda.ipynb` absent. |
| `ML_Ch03_Regression.pdf` | Machine Learning — Ch. 3: Regression | Cours (slides Beamer) | 45 | Exploitable | Formules et pseudo-codes intacts. Notebook `ch03_regression.ipynb` absent. |
| `ML_Ch04_Classification.pdf` | Machine Learning — Ch. 4: Classification | Cours (slides Beamer) | 55 | Exploitable | Très dense et complet. Notebook `ch04_classification.ipynb` absent. |
| `ML_Ch05_DimReduction.pdf` | Machine Learning — Ch. 5: Dimensionality Reduction | Cours (slides Beamer) | 32 | Exploitable | UMAP cité dans le titre section 5 mais non traité. Notebook absent. |
| `ML_Ch06_Clustering.pdf` | Machine Learning — Ch. 6: Clustering | Cours (slides Beamer) | 41 | Exploitable | Clustering spectral illustré sans théorie. Notebook absent. |
| `TP1_Exploration_DimReduction (1).pdf` | Lab 1 — Exploration and Dimensionality Reduction (TB) | TP (énoncé) | 10 | Exploitable | Simulateur `src/simulate.py` fourni en Annexe A. Pas de corrigé. |
| `TP2_Regression_QSAR.txt` / `.pdf` | Lab 2 — Regression: Predicting antimalarial potency (QSAR) | TP (énoncé) | 10 | Exploitable | Générateur RDKit fourni en Annexe A. Pas de corrigé. |
| `TP3_Classification_TB_Resistance.pdf` | Lab 3 — Classification: TB drug resistance (CRyPTIC) | TP (énoncé) | 8 | Partiellement exploitable | Simulateur `simulate_cryptic.py` incomplet (seule `solve_intercept` en Annexe A). Pas de corrigé. |
| `TP4_Clustering_MalariaCellAtlas.pdf` | Lab 4 — Clustering: Malaria Cell Atlas (scRNA-seq) | TP (énoncé) | 9 | Exploitable | Simulateur `src/simulate_cycle.py` complet en Annexe A. Pas de corrigé. |
