# Livrable 2 — Cartographie des connaissances

## 1. Analyse des données (AD)

### Module A — Fondements géométriques et réduction de dimension non supervisée
- **Fondements géométriques (`01-fondements-geometriques.pdf`)** : tableau individus-variables, nuages $N_I \subset \mathbb{R}^p$ et $N_K \subset \mathbb{R}^n$, métriques ($I_p$, $D_{1/s^2}$, Mahalanobis $V^{-1}$), inertie $I_g = \mathrm{Tr}(VM)$, dualité, projecteurs orthogonaux et Pythagore ($I_g = I_F + I_{F^\perp}$), formes quadratiques, ellipsoïdes, blanchiment ($Z = X_c V^{-1/2}$), SVD ($A = U\Sigma V^T$), théorème d'Eckart-Young-Mirsky.
- **ACP (`02-acp.pdf`)** : optimisation par Lagrangien ($S^2 M V = V \Lambda$), ACP normée vs non normée, choix du nombre d'axes (inertie cumulée, Kaiser, coude), composantes principales $C$ et facteurs $F$, qualité ($\cos^2$) et contribution ($CTR$), ACP duale ($W$, $G$), relations de transition, reconstitution, cercle des corrélations, éléments supplémentaires.
- **SVD & Text Mining / LSA (`03-svd-text-mining-lsa.pdf`)** : modèle vectoriel (BoW, TF-IDF lissé, normalisation $L_2$), similarité cosinus et distance sphérique, justification du non-centrage (creusité), LSA par SVD tronquée, coordonnées latentes documents/termes, protocole Folding-In.

### Module B — Partitionnement (Clustering)
- **K-means (`05-kmeans.pdf`)** : décomposition de Huygens ($I_T = I_W + I_B$), algorithme de Lloyd, convergence monotone, K-means++ ($D^2$-seeding), choix de $K$ (coude, Silhouette, Calinski-Harabasz), limites et couplage avec CAH. *(Note : la CAH annoncée en Leçon 04 est absente des sources.)*

### Module C — Décision bayésienne et Analyse Discriminante
- **Théorie de la décision (`poly-1.pdf`, `td-1.pdf`)** : pertes (0-1, coûts asymétriques, log-loss), risque conditionnel et global, classifieur de Bayes et optimalité, biais optimiste du risque empirique, hold-out stratifié, validation croisée, règle anti-data leakage.
- **AFD (`poly.pdf`, `td.pdf`, `tp.pdf`)** : décomposition de Huygens supervisée ($V = B + W$, cas pondéré), critère de Fisher / quotient de Rayleigh ($Bu = \lambda W u$), $W$-orthonormalité, corrélations canoniques, tests de Wilks ($\Lambda$) et Bartlett ($\chi^2$), affectation (Mahalanobis, espace réduit, coûts asymétriques), comparaison ACP vs AFD.
- **LDA & QDA (`poly-2.pdf`, `td-2.pdf`)** : modélisation générative gaussienne, hyperplan LDA (homoscédasticité), frontières coniques QDA (hétéroscédasticité), estimateurs sans biais, fléau de la dimension ($n_k \le p$), RDA de Friedman $(\lambda, \gamma)$, test $M$ de Box.

---

## 2. Machine Learning (ML)

- **Chapitre 1 — Fondements (`ML_Ch01_Foundations.pdf`)** : paradigme ML, définition de Mitchell ($T, E, P$), matrice $D$ (vues lignes/colonnes), taxonomie (supervisé, non-supervisé, semi-supervisé, batch/online), pipeline ML, split Train/Val/Test, data leakage, compromis biais-variance, contrat scikit-learn.
- **Chapitre 2 — EDA (`ML_Ch02_EDA.pdf`)** : types d'attributs, statistiques univariées (PMF/CDF, moyenne/médiane, variance `ddof=0` vs `n-1`), bivariées (covariance, corrélation $\cos\theta$, quartet d'Anscombe), multivariées ($\hat{\Sigma}$ produit interne vs externe, normalisation min-max/z-score), normale multivariée & Mahalanobis, malédiction de la dimension (hypersphères, concentration des distances, $\chi_d^2$), checklist EDA.
- **Chapitre 3 — Régression (`ML_Ch03_Regression.pdf`)** : OLS ($SSE$) vs LAD, régression bivariée et multiple (projection orthogonale, équations normales, singularité), $R^2$ et diagnostic des résidus, descente de gradient (Batch, SGD, Mini-batch, conditionnement $\kappa$), régularisation Ridge ($L_2$) et Lasso ($L_1$, sélection de variables), régression logistique (sigmoïde, log-vraisemblance, SGA, softmax).
- **Chapitre 4 — Classification (`ML_Ch04_Classification.pdf`)** : générative vs discriminative, Bayes & Naive Bayes (lissage de Laplace), $k$-NN, arbres de décision (Entropie, Gini, élagage), LDA/QDA, SVM (marge souple, dual, kernel trick), méthodes d'ensemble (Bagging, Random Forest, Boosting), évaluation (matrice de confusion, F1, ROC-AUC vs PR-AUC, seuils, test $t$ apparié).
- **Chapitre 5 — Réduction de dimension (`ML_Ch05_DimReduction.pdf`)** : PCA (variance max = erreur reconstruction min), SVD et Eckart-Young, Kernel PCA (centrage algébrique), embeddings non-linéaires (t-SNE et ses pièges), PCA dans un pipeline prédictif.
- **Chapitre 6 — Clustering (`ML_Ch06_Clustering.pdf`)** : $k$-means et $k$-means++, EM / GMM (sélection par BIC), clustering hiérarchique agglomératif (single, complete, average, Ward), DBSCAN ($\epsilon$, `minPts`), validation (Hopkins, ARI/AMI, Silhouette/CH/DB/Dunn).
- **Travaux Pratiques (`TP1` à `TP4`)** : application en bioinformatique/santé (tuberculose, paludisme, QSAR, scRNA-seq), protocoles pré-enregistrés, baselines, gestion du *data leakage* et de la dérive, progression MLOps (reproductibilité $\rightarrow$ MLflow $\rightarrow$ CI/CD + Registry $\rightarrow$ Docker/FastAPI + drift monitoring).
