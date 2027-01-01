# Livrable 6 — Rapport des lacunes et recommandations

## 1. Lacunes documentaires (à compléter à partir d'autres supports)
1. **Chapitre 04 d'Analyse des données manquant (CAH)** : la Classification Ascendante Hiérarchique est explicitement citée comme « leçon précédente » dans `05-kmeans.pdf`, mais le fichier est absent.
2. **Leçon 9 du syllabus AD absente** : cas d'étude exploratoire et intégration (`customer_churn.csv`).
3. **Datasets et notebooks compagnons absents** :
   - AD : `bank_clients.csv`, `australian_credit.csv`, `customer_churn.csv`, et les fichiers `solutions/01..05-tp1-solution.py`.
   - ML : `ch01_foundations.ipynb` à `ch06_clustering.ipynb`, et le script complet `src/simulate_cryptic.py` pour `TP3`.
4. **Absence quasi totale de corrigés** : aucun corrigé rédigé pour les quiz/exercices de `01`, `02`, `03`, `05`, `td`, `td-2`, ni pour les 4 TP de ML (`TP1`–`TP4`).

## 2. Éléments à vérifier auprès de l'enseignant / source fiable
- **Convention de variance ($n$ vs $n-1$)** : écart mineur signalé dans `02-acp.pdf` entre la théorie ($\frac{1}{n}X_c^T X_c$) et `scikit-learn` (`ddof=1`).
- **Symbole $\Sigma$ perdu dans `td-2.pdf`** (Exercice 1.3) lors de l'extraction texte : à vérifier sur le PDF original avant intégration.
- **Notions citées mais non développées** : UMAP (`ML_Ch05`), Clustering spectral, OPTICS et HDBSCAN (`ML_Ch06`), Elastic Net (`TP2`), Nested CV (`ML_Ch04`), calibration de probabilités (`TP3`).

## 3. Extensions pédagogiques facultatives (pour DATA QUEST)
- **Socle mathématique dédié (Monde 0 / rappels)** : les cours utilisent le théorème spectral, les multiplicateurs de Lagrange, le calcul matriciel ($\nabla_w$), la loi $\chi_d^2$ et le test $t$ de Student sans rappel formel.
- **Ponts MLOps** : les TP1–TP4 exigent MLflow, CI/CD, Docker, FastAPI et la détection de dérive (KS/PSI), qui n'ont pas de support de cours théorique dans `ML_Ch01`–`ML_Ch06`.
- **Domaines hors corpus actuel** : Deep Learning (CNN, RNN, Transformers), séries temporelles, systèmes de recommandation, AFC/ACM (pour variables catégorielles en AD).
