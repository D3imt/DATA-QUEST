# Livrable 3 — Référentiel des notions (extrait structuré des notions pivots)

> Chaque notion est rattachée à son document source, avec formule clé, prérequis et niveau de difficulté estimé (1 = Découverte, 2 = Intermédiaire, 3 = Avancé).

| ID | Notion | Description | Source(s) | Formule / Propriété clé | Prérequis | Diff. |
|---|---|---|---|---|---|---|
| `AD-GEO-01` | Nuages $N_I, N_K$ & Inertie | Représentation duale individus/variables et dispersion totale | `01-fondements-geometriques.pdf` (p. 2–5) | $I_g = \mathrm{Tr}(VM)$ | Algèbre linéaire (matrices, trace) | 2 |
| `AD-GEO-02` | Métrique de Mahalanobis | Distance prenant en compte la covariance | `01-fondements-geometriques.pdf`, `ML_Ch02_EDA.pdf` | $d_M(x,\mu) = \sqrt{(x-\mu)^T\Sigma^{-1}(x-\mu)}$ | Matrice de covariance, inverse | 2 |
| `AD-GEO-03` | SVD & Eckart-Young | Décomposition en valeurs singulières et approximation de rang $k$ | `01-fondements-geometriques.pdf`, `ML_Ch05_DimReduction.pdf` | $A = U\Sigma V^T$, $\|A-A_k\|_F^2 = \sum_{\ell>k}\sigma_\ell^2$ | Valeurs propres, normes matricielles | 3 |
| `AD-ACP-01` | ACP (normée / non normée) | Axes orthogonaux maximisant l'inertie projetée | `02-acp.pdf` (p. 2–6), `ML_Ch05_DimReduction.pdf` | $S^2 M V = V \Lambda$, $C = X_c M V$ | `AD-GEO-01`, Lagrangien | 2 |
| `AD-ACP-02` | Qualité ($\cos^2$) & Contribution ($CTR$) | Diagnostic d'interprétation des individus | `02-acp.pdf` (p. 7–9) | $CTR_k(i) = p_i c_{ik}^2 / \lambda_k$ | `AD-ACP-01` | 2 |
| `AD-TXT-01` | TF-IDF & Similarité cosinus | Pondération textuelle et mesure d'angle | `03-svd-text-mining-lsa.pdf` (p. 3–10) | $d_{\cos}(x,y) = 1 - \frac{x^T y}{\|x\|\|y\|}$ | Produit scalaire, norme $L_2$ | 1 |
| `AD-TXT-02` | LSA & Folding-In | Réduction de dimension sémantique sans centrage | `03-svd-text-mining-lsa.pdf` (p. 11–18) | $X_k = U_k\Sigma_k V_k^T$, $q_k = q V_k$ | `AD-GEO-03`, `AD-TXT-01` | 3 |
| `AD-CLU-01` | Théorème de Huygens (Clustering) | Décomposition inertie totale = intra + inter | `05-kmeans.pdf` (p. 2–3) | $I_T = I_W(\mathcal{P}) + I_B(\mathcal{P})$ | `AD-GEO-01` | 2 |
| `AD-CLU-02` | K-means (Lloyd) & K-means++ | Partitionnement par minimisation alternée | `05-kmeans.pdf` (p. 4–7), `ML_Ch06_Clustering.pdf` | $P(\mu_{m+1}=x_i) \propto D(x_i)^2$ | `AD-CLU-01`, distance euclidienne | 2 |
| `AD-DEC-01` | Classifieur de Bayes & Risque | Règle optimale minimisant le risque espéré | `poly-1.pdf` (p. 2–5) | $g^*(x) = \arg\max_k \omega_k p_k(x)$ | Probabilités conditionnelles | 2 |
| `AD-AFD-01` | Critère de Fisher & Wilks | Séparation max inter/intra et test de significativité | `poly.pdf` (p. 3–6), `tp.pdf` | $Bu = \lambda Wu$, $\Lambda = \prod (1+\lambda_k)^{-1}$ | `AD-GEO-01`, valeurs propres | 3 |
| `AD-LDA-01` | LDA, QDA & RDA de Friedman | Modèles génératifs gaussiens et régularisation | `poly-2.pdf` (p. 2–9), `ML_Ch04_Classification.pdf` | $\hat{\Sigma}_k(\lambda,\gamma) = (1-\gamma)\hat{\Sigma}_k(\lambda) + \gamma\frac{\mathrm{tr}}{p}I_p$ | `AD-DEC-01`, `AD-AFD-01` | 3 |
| `ML-FND-01` | Compromis Biais-Variance | Décomposition de l'erreur quadratique attendue | `ML_Ch01_Foundations.pdf` | $\mathbb{E}[(y-\hat{f})^2] = \text{Biais}^2 + \text{Var} + \sigma^2$ | Espérance, variance | 2 |
| `ML-FND-02` | Data Leakage | Fuite d'information du jeu de test vers l'entraînement | `ML_Ch01_Foundations.pdf`, `poly-1.pdf` | Toujours ajuster le preprocessing *dans* la CV | Pipeline ML, Train/Test split | 1 |
| `ML-EDA-01` | Malédiction de la dimension | Concentration des distances et volume en grande dimension | `ML_Ch02_EDA.pdf` | $\frac{d_{\max}-d_{\min}}{d_{\min}} \to 0$ | Normes, loi $\chi_d^2$ | 2 |
| `ML-REG-01` | Moindres carrés (OLS) & Gradient | Estimation linéaire et optimisation itérative | `ML_Ch03_Regression.pdf` | $\tilde{w} = (\tilde{D}^T\tilde{D})^{-1}\tilde{D}^T Y$ | Algèbre matricielle, dérivées | 2 |
| `ML-REG-02` | Régularisation Ridge ($L_2$) & Lasso ($L_1$) | Pénalisation contre le surapprentissage / sélection | `ML_Ch03_Regression.pdf`, `TP2` | $\min \|Y-\tilde{D}\tilde{w}\|^2 + \alpha\|w\|_p^p$ | `ML-REG-01`, normes $L_1/L_2$ | 2 |
| `ML-REG-03` | Régression logistique | Classification probabiliste linéaire | `ML_Ch03_Regression.pdf` | $\pi(x) = (1+e^{-(b+w^Tx)})^{-1}$ | `ML-REG-01`, log-vraisemblance | 2 |
| `ML-CLS-01` | Arbres, Random Forest & Boosting | Partitionnement par pureté et méthodes d'ensemble | `ML_Ch04_Classification.pdf` | Impureté Gini / Entropie | Probabilités, `ML-FND-01` | 2 |
| `ML-CLS-02` | SVM & Kernel Trick | Marge maximale et projection implicite | `ML_Ch04_Classification.pdf` | $K(x_i,x_j) = \phi(x_i)^T\phi(x_j)$ | Produit scalaire, optimisation | 3 |
| `ML-CLS-03` | Évaluation (ROC-AUC vs PR-AUC) | Mesure de performance en classes déséquilibrées | `ML_Ch04_Classification.pdf`, `TP3` | PR-AUC préférable si prévalence faible | Matrice de confusion | 2 |
| `ML-CLU-01` | GMM / EM & DBSCAN | Clustering probabiliste et par densité | `ML_Ch06_Clustering.pdf`, `TP4` | BIC pour GMM ; $\epsilon$, `minPts` pour DBSCAN | `AD-CLU-02`, loi normale | 3 |
