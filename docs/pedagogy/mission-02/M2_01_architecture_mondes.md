# M2_01 — Architecture consolidée des 10 mondes de DATA QUEST

## 1. Principe directeur
L'univers cible de DATA QUEST repose sur **10 mondes complémentaires**. Les 4 regroupements de la Mission 01 étaient une classification intermédiaire des 22 documents disponibles ; ils sont ici **redistribués dans les 10 mondes de référence** selon leur nature scientifique réelle.

Pour chaque monde, l'état de couverture documentaire actuelle est indiqué :
- **Documenté** : les supports actuels permettent de construire des chapitres complets.
- **Partiellement documenté** : certains sujets sont couverts, mais des briques essentielles manquent.
- **Non documenté** : aucun support dans `content/source-materials/` (besoins futurs uniquement).

---

## 2. État de couverture et contenu des 10 mondes

### Monde 1 — Mathematical Foundations *(Partiellement documenté)*
- **Couverture actuelle** : uniquement la géométrie des espaces $\mathbb{R}^p$ et $\mathbb{R}^n$, les métriques (euclidienne, standardisée, Mahalanobis), les projecteurs orthogonaux, les formes quadratiques, la SVD et le théorème d'Eckart-Young (`01-fondements-geometriques.pdf`).
- **Chapitre documenté** :
  - *Chapitre 1.1 : Fondements géométriques et boîte à outils matricielle* (`01-fondements-geometriques.pdf`).
- **Besoins futurs (non documentés)** : rappels formels d'algèbre linéaire (théorème spectral), calcul différentiel ($\nabla$, Lagrangien), probabilités et lois usuelles ($\chi_d^2$, normale).

### Monde 2 — Programming for Data *(Non documenté)*
- **Couverture actuelle** : aucun cours dédié à Python, NumPy, Pandas ou Git. Des extraits de code `scikit-learn`/`pandas`/`numpy` existent dans les cours et TP, mais sans progression d'apprentissage du langage.
- **Besoins futurs** : bases Python, structures de données, POO, NumPy, Pandas, Git.

### Monde 3 — Data Analysis *(Documenté)*
- **Chapitres documentés** :
  - *Chapitre 3.1 : Analyse Exploratoire des Données (EDA)* — types d'attributs, univarié/bivarié (covariance, corrélation, Quartet d'Anscombe), multivarié, malédiction de la dimension, checklist EDA (`ML_Ch02_EDA.pdf`, `TP1`).
  - *Chapitre 3.2 : Hygiène du Pipeline et Préparation* — split Train/Val/Test, *data leakage* (notion transversale introduite ici) (`ML_Ch01_Foundations.pdf`, `poly-1.pdf`).
- **Besoins futurs** : collecte/importation avancée, nettoyage systématique, Data Storytelling.

### Monde 4 — Data Engineering *(Non documenté)*
- **Couverture actuelle** : aucune (SQL, ETL/ELT, entrepôts, Big Data absents des 22 PDFs).

### Monde 5 — Statistical Intelligence *(Partiellement documenté)*
- **Chapitre documenté** :
  - *Chapitre 5.1 : Théorie de la Décision Bayésienne* — fonctions de perte (0-1, coûts asymétriques, log-loss), risque conditionnel/global, classifieur de Bayes, estimation honnête du risque (`poly-1.pdf`, `td-1.pdf`).
- **Besoins futurs** : inférence statistique, estimation par intervalle, tests d'hypothèses généraux (seuls Wilks/Bartlett et Box $M$ sont vus en contexte AFD/LDA).

### Monde 6 — Supervised Machine Learning *(Documenté)*
- **Chapitres documentés** :
  - *Chapitre 6.1 : Régression linéaire et régularisation* — OLS, géométrie, gradient descent (Batch/SGD), Ridge ($L_2$) et Lasso ($L_1$) (`ML_Ch03_Regression.pdf`, `TP2_Regression_QSAR.pdf`).
  - *Chapitre 6.2 : Régression logistique* — sigmoïde, log-vraisemblance, SGA, softmax (`ML_Ch03_Regression.pdf`).
  - *Chapitre 6.3 : Analyse Discriminante (AFD, LDA, QDA, RDA)* — approche factorielle de Fisher/Rayleigh, Wilks/Bartlett, modélisation générative gaussienne, frontières linéaires/coniques, régularisation de Friedman (`poly.pdf`, `td.pdf`, `tp.pdf`, `poly-2.pdf`, `td-2.pdf`, `ML_Ch04_Classification.pdf`). *(Conserve un lien pédagogique avec le Monde 7 pour la comparaison ACP vs AFD.)*
  - *Chapitre 6.4 : Classification avancée et Ensembles* — Naive Bayes, $k$-NN, Arbres de décision, Random Forest, Boosting, SVM & Kernel Trick (`ML_Ch04_Classification.pdf`).
  - *Chapitre 6.5 : Évaluation des modèles supervisés* — matrice de confusion, F1, ROC-AUC vs PR-AUC, seuils, validation croisée stratifiée, test $t$ apparié (`ML_Ch04_Classification.pdf`, `TP3_Classification_TB_Resistance.pdf`).

### Monde 7 — Unsupervised Learning *(Documenté)*
- **Chapitres documentés** :
  - *Chapitre 7.1 : Analyse en Composantes Principales (ACP / PCA)* — formulation, Lagrangien, $\cos^2$/$CTR$, cercle des corrélations, PCA dans un pipeline (`02-acp.pdf`, `ML_Ch05_DimReduction.pdf`, `TP1`).
  - *Chapitre 7.2 : Réduction de dimension avancée* — Kernel PCA, t-SNE (`ML_Ch05_DimReduction.pdf`).
  - *Chapitre 7.3 : Partitionnement par K-means* — Huygens, Lloyd, K-means++, choix de $K$ (`05-kmeans.pdf`, `ML_Ch06_Clustering.pdf`).
  - *Chapitre 7.4 : Clustering avancé et Validation* — GMM/EM, CAH (Ward — *rappel : cours AD Ch04 manquant, couvert uniquement via ML Ch06*), DBSCAN, Hopkins, ARI/AMI, Silhouette (`ML_Ch06_Clustering.pdf`, `TP4_Clustering_MalariaCellAtlas.pdf`).

### Monde 8 — Deep Learning & AI *(Non documenté)*
- **Couverture actuelle** : aucune (explicitement marqué *out of scope* dans `ML_Ch01_Foundations.pdf`).

### Monde 9 — Applied Data Science *(Partiellement documenté)*
- **Chapitre documenté** :
  - *Chapitre 9.1 : Text Mining et Analyse Sémantique Latente (LSA)* — BoW, TF-IDF, similarité cosinus, SVD tronquée, Folding-In (`03-svd-text-mining-lsa.pdf`).
- **Applications bioinformatiques/santé** : les `TP1` à `TP4` fournissent des études de cas réels (tuberculose, paludisme, QSAR, scRNA-seq).
- **Besoins futurs** : séries temporelles, systèmes de recommandation, données géospatiales, graphes.

### Monde 10 — Data in Production *(Partiellement documenté)*
- **Couverture actuelle** : aucun cours théorique dédié, mais une **progression MLOps pratique** est intégrée dans les TP (`TP1` reproductibilité → `TP2` MLflow → `TP3` CI/CD & Model Registry → `TP4` Docker, FastAPI, Drift Monitoring KS/PSI).

---

## 3. Connaissances transversales
- **Data Leakage** : lié à la préparation (Monde 3), la validation (Monde 5/6) et les pipelines (Monde 7).
- **Validation croisée & Compromis Biais-Variance** : s'appliquent à la régression, la classification et la réduction de dimension en pipeline.
- **Programmation Python (`scikit-learn`, `numpy`, `pandas`)** : utilisée dans les Mondes 1, 3, 6, 7, 9, 10.
