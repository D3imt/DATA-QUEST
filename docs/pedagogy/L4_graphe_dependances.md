# Livrable 4 — Graphe des dépendances pédagogiques

Ce graphe synthétise les prérequis réels extraits des 22 documents (Analyse des données + Machine Learning).

```mermaid
flowchart TD
    %% Socle Math & Géométrie
    MATH["Prérequis Mathématiques\n(Algèbre linéaire, Dérivées, Probabilités)"]
    GEO["Fondements Géométriques\n(Nuages, Métriques, Inertie, Mahalanobis)"]
    SVD["SVD & Eckart-Young"]

    MATH --> GEO
    GEO --> SVD

    %% Branche Réduction de dimension & EDA
    EDA["EDA & Malédiction de la dimension\n(Ch02 ML)"]
    ACP["ACP & Cercle des corrélations\n(02-acp, Ch05 ML)"]
    LSA["Text Mining / LSA\n(03-svd-text-mining-lsa)"]
    NL["Kernel PCA & t-SNE\n(Ch05 ML)"]

    GEO --> EDA
    GEO --> ACP
    SVD --> ACP
    SVD --> LSA
    ACP --> NL

    %% Branche Clustering
    CLU_H["Huygens & K-means / K-means++\n(05-kmeans, Ch06 ML)"]
    CLU_A["GMM/EM, CAH, DBSCAN & Validation ARI\n(Ch06 ML, TP4)"]
    GEO --> CLU_H
    CLU_H --> CLU_A
    ACP --> CLU_A

    %% Branche Supervisé
    FND["Fondements ML\n(Biais-Variance, Pipeline, Data Leakage)"]
    REG["Régression OLS, Gradient, Ridge/Lasso\n(Ch03 ML, TP2)"]
    LOG["Régression Logistique\n(Ch03 ML)"]
    BAY["Décision Bayésienne & Pertes\n(poly-1, td-1)"]
    AFD["AFD, LDA, QDA & RDA\n(poly, poly-2, tp, Ch04 ML)"]
    CLS["Arbres, RF, Boosting, SVM & PR-AUC\n(Ch04 ML, TP3)"]

    MATH --> FND
    EDA --> FND
    FND --> REG
    REG --> LOG
    MATH --> BAY
    BAY --> AFD
    GEO --> AFD
    FND --> CLS
    LOG --> CLS
    AFD --> CLS
```

## Chaînes de progression recommandées
1. **Parcours Analyse Exploratoire :** `MATH` → `GEO` → `EDA` → `ACP` → `LSA` / `CLU_H`.
2. **Parcours Apprentissage Supervisé :** `MATH` → `FND` → `REG` → `LOG` → `BAY` → `AFD` → `CLS`.
3. **Parcours Pratique (TP1–TP4) :** chaque TP mobilise le cours associé + `FND` (anti-leakage) + `ACP`/`EDA` pour le diagnostic.
