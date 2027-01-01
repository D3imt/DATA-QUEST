# M2_02 — Graphe des dépendances pédagogiques corrigé

## 1. Typologie des relations
Contrairement à la Mission 01 qui utilisait une flèche unique, nous distinguons 5 types de relations dans un **graphe orienté acyclique (DAG)** :
1. **Prérequis indispensable (`-->`)** : nécessaire pour comprendre ou appliquer la notion cible.
2. **Connaissance utile (`-.->`)** : facilite la compréhension mais n'est pas bloquante.
3. **Approfondissement (`==>`)** : prolonge ou généralise directement la notion source.
4. **Fondements partagés (`<-->`)** : reposent sur les mêmes outils mathématiques.
5. **Transversal** : s'applique à plusieurs branches sans être un prérequis linéaire unique (ex. *Data Leakage*).

---

## 2. Graphe corrigé (DAG)

```mermaid
flowchart TD
    %% Socle
    MATH["Mathématiques\n(Algèbre linéaire, Dérivées, Probabilités)"]
    GEO["Fondements Géométriques\n(Nuages, Métriques, Inertie, Mahalanobis)"]
    SVD["SVD & Eckart-Young"]

    %% Monde 3 & Transverse
    EDA["EDA & Malédiction de la dimension"]
    PIPE["Pipeline ML, Split & Data Leakage\n(Transversal)"]

    %% Monde 7 (Non supervisé) & Monde 9 (LSA)
    ACP["ACP / PCA"]
    NL["Kernel PCA & t-SNE"]
    LSA["Text Mining / LSA\n(Monde 9)"]
    KMEANS["K-means / K-means++"]
    CLU_ADV["GMM/EM, CAH, DBSCAN & ARI"]

    %% Monde 5 & 6 (Supervisé)
    BAY["Décision Bayésienne & Pertes"]
    REG["Régression linéaire (OLS, Ridge, Lasso)"]
    LOG["Régression logistique"]
    AFD["AFD / LDA / QDA / RDA"]
    CLS["Arbres, RF, Boosting, SVM"]
    EVAL["Évaluation (ROC-AUC, PR-AUC, CV)"]

    %% Relations
    MATH --> GEO
    GEO --> SVD
    GEO --> EDA

    GEO --> ACP
    SVD -.-> ACP
    SVD --> LSA
    ACP ==> NL

    GEO --> KMEANS
    KMEANS ==> CLU_ADV
    ACP -.-> CLU_ADV

    MATH --> BAY
    BAY --> AFD
    GEO --> AFD

    MATH --> REG
    MATH --> LOG
    REG -.-> LOG

    LOG -.-> CLS
    AFD -.-> CLS
    PIPE -.-> REG
    PIPE -.-> CLS
    PIPE -.-> ACP
    REG --> EVAL
    LOG --> EVAL
    CLS --> EVAL
```

---

## 3. Corrections majeures par rapport à la Mission 01

| Relation | Ancien statut (M1) | Nouveau statut (M2) | Justification pédagogique |
|---|---|---|---|
| **Régression linéaire → Régression logistique** | Prérequis strict | **Connaissance utile / Fondements partagés** | La logistique repose sur la sigmoïde et la log-vraisemblance, pas sur les moindres carrés. Elle peut être comprise directement avec les dérivées et probabilités. |
| **Régression logistique → Décision bayésienne** | Chaîne linéaire | **Indépendantes** | La décision bayésienne est un cadre probabiliste général (Monde 5) qui précède l'AFD/LDA, pas la régression logistique (approche discriminative). |
| **Décision bayésienne → Méthodes discriminantes** | Lien implicite | **Prérequis indispensable** | LDA et QDA dérivent directement de la règle de Bayes sous hypothèse gaussienne (`poly-1` → `poly-2`). |
| **ACP → SVD → LSA** | SVD prérequis strict de ACP | **SVD utile pour ACP, indispensable pour LSA** | L'ACP se formule par diagonalisation de $S^2 M$ (`02-acp.pdf`) sans exiger la SVD au préalable. En revanche, la LSA (`03-svd-text-mining-lsa.pdf`) repose directement sur la SVD tronquée sans centrage. |
| **Clustering ↔ Réduction de dimension** | ACP prérequis du clustering | **Connaissance utile seulement** | K-means et CAH s'appuient sur les métriques et Huygens (`GEO`), pas sur l'ACP. L'ACP est utile en prétraitement haute dimension (`TP4`). |
| **Data Leakage → Régression** | Prérequis en amont | **Notion transversale (`PIPE`)** | Le *Data Leakage* concerne toute évaluation expérimentale (split, scaling, sélection de variables), pas uniquement la régression. |
