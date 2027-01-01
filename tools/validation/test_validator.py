"""Suite de tests pour le validateur inter-fichiers DATA QUEST."""

import json
import shutil
import tempfile
from pathlib import Path
from validator import validate_content_tree

BASE = Path(__file__).resolve().parents[2]
SCHEMA_DIR = BASE / "content" / "schemas"
PROCESSED_DIR = BASE / "content" / "processed"


def run_tests() -> None:
    results = []

    # 1. Test complet du chapitre pilote ACP réel
    errs = validate_content_tree(PROCESSED_DIR, SCHEMA_DIR)
    assert len(errs) == 0, f"Chapitre ACP invalide : {errs}"
    results.append(("Chapitre pilote ACP complet", True, "0 erreur"))

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)

        # 2. Référence inexistante
        shutil.copytree(PROCESSED_DIR, tmp_path / "t2")
        (tmp_path / "t2/units/U-ACP-01.json").unlink()
        e2 = validate_content_tree(tmp_path / "t2", SCHEMA_DIR)
        assert any("U-ACP-01" in e for e in e2)
        results.append(("Référence inexistante détectée", True, e2[0]))

        # 3. Identifiant dupliqué
        shutil.copytree(PROCESSED_DIR, tmp_path / "t3")
        shutil.copy(tmp_path / "t3/units/U-ACP-01.json", tmp_path / "t3/units/U-ACP-01-dup.json")
        e3 = validate_content_tree(tmp_path / "t3", SCHEMA_DIR)
        assert any("dupliqué" in e for e in e3)
        results.append(("Identifiant dupliqué détecté", True, e3[0]))

        # 4. Hiérarchie incohérente
        shutil.copytree(PROCESSED_DIR, tmp_path / "t4")
        ch = json.loads((tmp_path / "t4/chapters/CH-07-01.json").read_text())
        ch["world_id"] = "W-99"
        (tmp_path / "t4/chapters/CH-07-01.json").write_text(json.dumps(ch))
        e4 = validate_content_tree(tmp_path / "t4", SCHEMA_DIR)
        assert any("Incohérence hiérarchique" in e or "inexistant" in e for e in e4)
        results.append(("Hiérarchie incohérente détectée", True, e4[0]))

        # 5. Cycle dans les prérequis
        shutil.copytree(PROCESSED_DIR, tmp_path / "t5")
        l1 = json.loads((tmp_path / "t5/lessons/L-07-01-01.json").read_text())
        l1["prerequisites"].append({"target_id": "L-07-01-02", "relation_type": "required"})
        (tmp_path / "t5/lessons/L-07-01-01.json").write_text(json.dumps(l1))
        e5 = validate_content_tree(tmp_path / "t5", SCHEMA_DIR)
        assert any("Cycle détecté" in e for e in e5)
        results.append(("Cycle dans les prérequis détecté", True, e5[0]))

        # 6. Indice de réponse quiz hors limites
        shutil.copytree(PROCESSED_DIR, tmp_path / "t6")
        q = json.loads((tmp_path / "t6/activities/A-ACP-02.json").read_text())
        q["payload"]["questions"][0]["correct_indices"] = [99]
        (tmp_path / "t6/activities/A-ACP-02.json").write_text(json.dumps(q))
        e6 = validate_content_tree(tmp_path / "t6", SCHEMA_DIR)
        assert any("hors limites" in e for e in e6)
        results.append(("Indice quiz hors limites détecté", True, e6[0]))

        # 7. Contenu invalide selon son schéma
        shutil.copytree(PROCESSED_DIR, tmp_path / "t7")
        u = json.loads((tmp_path / "t7/units/U-ACP-01.json").read_text())
        u["type"] = "invalid_type"
        (tmp_path / "t7/units/U-ACP-01.json").write_text(json.dumps(u))
        e7 = validate_content_tree(tmp_path / "t7", SCHEMA_DIR)
        assert any("Schéma" in e for e in e7)
        results.append(("Contenu invalide selon schéma détecté", True, e7[0]))

    for name, ok, msg in results:
        print(f"[PASS] {name} -> {msg}")
    print(f"\nTOTAL: {len(results)}/{len(results)} scénarios réussis.")


if __name__ == "__main__":
    run_tests()
