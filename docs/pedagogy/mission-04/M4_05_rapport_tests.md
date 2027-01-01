# M4_05 — Rapport des tests

**Suite exécutée :** `python3 tools/validation/test_validator.py`
**Résultat :** **7/7 scénarios réussis** :
1. Chapitre pilote ACP complet : **0 erreur**
2. Référence inexistante (`U-ACP-01` supprimée) : **détectée**
3. Identifiant dupliqué (`U-ACP-01`) : **détecté**
4. Hiérarchie incohérente (`CH-07-01` $\to$ `W-99`) : **détectée**
5. Cycle dans les prérequis (`L-07-01-01 -> L-07-01-02 -> L-07-01-01`) : **détecté**
6. Indice quiz hors limites (`99`) : **détecté**
7. Contenu invalide selon schéma (`type: invalid_type`) : **détecté**
