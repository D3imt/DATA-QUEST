# M2_07 — Chapitre pilote : Analyse en Composantes Principales (ACP / PCA)

**Monde :** Monde 7 — *Unsupervised Learning*
**Sources principales :** `02-acp.pdf` (19 p.), `ML_Ch05_DimReduction.pdf` (32 p.), `TP1_Exploration_DimReduction (1).pdf` (10 p.).
**Principe de modularité :** Chaque unité est identifiée de manière unique (`U-ACP-*` pour les contenus, `A-ACP-*` pour les activités), autonome, réutilisable et reliée à des objectifs précis. Les notions déjà définies dans le Monde 1 (`U-GEO-*`) sont **référencées sans duplication**.

---

## Leçon 1 — Intuition géométrique et formulation mathématique
- **Objectifs pédagogiques :** Comprendre le compromis variance maximale / erreur de reconstruction minimale ; maîtriser la différence entre ACP non normée et ACP normée ; savoir poser et résoudre le problème d'optimisation par Lagrangien.
- **Prérequis :** `U-GEO-01` (nuages $N_I, N_K$ et inertie $I_g = \mathrm{Tr}(VM)$), `U-GEO-02` (métriques $I_p$ et $D_{1/s^2}$).

| ID | Type | Catégorie | Contenu / Action & Exigences | Source |
|---|---|---|---|---|
| `U-ACP-01` | `text` | Contenu | Problème de la haute dimension et intuition géométrique de la projection orthogonale. | `02-acp.pdf` p. 1 |
| `A-ACP-01` | `simulation` | Activité | Orienter un axe sur un nuage 2D et observer en direct la variance projetée vs l'erreur résiduelle. | `ML_Ch05` |
| `U-ACP-02` | `definition` | Contenu | ACP non normée ($M=I_p$, matrice $S^2$) vs ACP normée ($M=D_{1/s^2}$, matrice de corrélation $R$). | `02-acp.pdf` p. 4–5 |
| `U-ACP-03` | `formula` | Contenu | Équation aux valeurs propres $S^2 M V = V \Lambda$ ($V^T M V = I_p$), composantes $C = X_c M V$, facteurs $F = C\Lambda^{-1/2}$ (avec légende des symboles et interprétation). | `02-acp.pdf` p. 2–6 |
| `U-ACP-04` | `proof` | Contenu | Démonstration par multiplicateur de Lagrange ($\max v_1^T M S^2 M v_1$ s.c. $v_1^T M v_1 = 1$) et équivalence Pythagore (variance max = reconstruction min). | `02-acp.pdf` p. 2–3, `ML_Ch05` |
| `A-ACP-02` | `quiz` | Activité | 3 QCM sur le choix ACP normée vs non normée et l'orthogonalité des composantes. | `02-acp.pdf` sec. 9 |

---

## Leçon 2 — Choix du nombre d'axes et interprétation ($\cos^2$, $CTR$, Cercle)
- **Objectifs pédagogiques :** Sélectionner $k$ axes pertinents ; interpréter la qualité de représentation ($\cos^2$) et la contribution ($CTR$) des individus ; lire un cercle des corrélations.
- **Prérequis :** Leçon 1 (`U-ACP-03`).

| ID | Type | Catégorie | Contenu / Action & Exigences | Source |
|---|---|---|---|---|
| `U-ACP-05` | `text` | Contenu | Critères de choix de $k$ : inertie cumulée (70–85 %), règle de Kaiser ($\lambda_k > 1$), règle du coude (*scree plot*). | `02-acp.pdf` p. 6 |
| `U-ACP-06` | `formula` | Contenu | Qualité $\cos^2(\theta_{ik}) = c_{ik}^2 / d^2(x_i, g)$ et contribution $CTR_k(i) = p_i c_{ik}^2 / \lambda_k$ (seuil d'alerte $> p_i$), avec interprétation géométrique. | `02-acp.pdf` p. 7–8 |
| `U-ACP-07` | `visualization` | Contenu | Scree plot et cercle des corrélations ($\sum r^2(x_j, c_k) = 1$) sur `wholesale_customers.csv`. | `02-acp.pdf` p. 12–14 |
| `U-ACP-08` | `example` | Contenu | Résolution pas-à-pas d'un micro-tableau $3\times 2$ centré-réduit (valeurs propres, $C$, $\cos^2$, $CTR$). | `02-acp.pdf` exo 10.1 |
| `A-ACP-03` | `exercise` | Activité | Exercice progressif : interpréter un cercle des corrélations sportives et identifier les individus atypiques. | `02-acp.pdf` exo 10.3 |

---

## Leçon 3 — Implémentation Python et intégration dans un Pipeline
- **Objectifs pédagogiques :** Implémenter l'ACP avec `scikit-learn` ; relier les attributs Python (`components_`, `explained_variance_ratio_`) aux formules mathématiques ($V$, $\lambda_k/\mathrm{Tr}$) ; éviter le *data leakage*.
- **Prérequis :** Leçon 2, `U-PIPE-01` (référence transversale au *Data Leakage* du Monde 3).

| ID | Type | Catégorie | Contenu / Action & Exigences | Source |
|---|---|---|---|---|
| `U-ACP-09` | `code` | Contenu | Pipeline `make_pipeline(StandardScaler(), PCA())` sur `wholesale_customers.csv` avec correspondance explicite entre code et formules ($n$ vs $n-1$). | `02-acp.pdf` sec. 8 |
| `A-ACP-04` | `exercise` | Activité | Exercice guidé puis autonome : détecter et corriger un *data leakage* (scaling avant split) dans un script `PCA` + `LogisticRegression`. | `ML_Ch05` |

---

## Leçon 4 — Étude de cas et Mission finale : Diagnostic de la tuberculose
- **Objectifs pédagogiques :** Mobiliser l'ACP comme outil de diagnostic sur des données réelles de haute dimension ($p \gg n$) et interpréter scientifiquement les résultats.
- **Source :** `TP1_Exploration_DimReduction (1).pdf` (simulateur `src/simulate.py`).

| ID | Type | Catégorie | Contenu / Action & Exigences | Source |
|---|---|---|---|---|
| `A-ACP-05` | `case_study` | Activité | Explorer les données transcriptomiques simulées de tuberculose dans le Laboratoire (vérifier distributions et variance). | `TP1` |
| `A-ACP-06` | `mission` | Activité | **Mission finale :** Diagnostiquer l'effet *batch*/site sur PC1 ($|r|=0.995$ vs diagnostic $|r|=0.008$), comparer 10 composantes PCA vs 10 gènes et rédiger une note d'analyse critique justifiant les choix. | `TP1` |

*(Note : les corrigés des exercices de `02-acp.pdf` et du `TP1` sont absents des sources et devront être rédigés lors de la phase de médiatisation.)*
