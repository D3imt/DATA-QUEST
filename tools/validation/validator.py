"""Validateur inter-fichiers réutilisable pour les contenus pédagogiques de DATA QUEST."""

import json
from pathlib import Path
from typing import Any
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

FOLDER_TO_SCHEMA = {
    "worlds": "world.schema.json",
    "chapters": "chapter.schema.json",
    "lessons": "lesson.schema.json",
    "units": "unit.schema.json",
    "activities": "activity.schema.json",
}


def load_schemas(schema_dir: Path) -> tuple[dict[str, dict], Registry]:
    """Charge les schémas JSON Schema Draft 2020-12 et construit le registre $ref."""
    schemas: dict[str, dict] = {}
    resources = []
    for path in sorted(schema_dir.glob("*.schema.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        schemas[path.name] = data
        resources.append((data["$id"], Resource.from_contents(data)))
    return schemas, Registry().with_resources(resources)


def load_and_validate_files(
    content_dir: Path, schemas: dict[str, dict], registry: Registry
) -> tuple[dict[str, tuple[str, Path, dict]], list[str]]:
    """Valide chaque fichier individuellement et collecte les entités (détecte les doublons)."""
    entities: dict[str, tuple[str, Path, dict]] = {}
    errors: list[str] = []

    for folder, schema_name in FOLDER_TO_SCHEMA.items():
        folder_path = content_dir / folder
        if not folder_path.exists():
            continue
        validator = Draft202012Validator(schemas[schema_name], registry=registry)
        for file_path in sorted(folder_path.glob("*.json")):
            try:
                data = json.loads(file_path.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                errors.append(f"[{file_path.name}] JSON invalide : {exc}")
                continue

            for err in validator.iter_errors(data):
                errors.append(f"[{file_path.name}] Schéma ({schema_name}) : {err.message}")

            entity_id = data.get("id")
            if isinstance(entity_id, str):
                if entity_id in entities:
                    prev_path = entities[entity_id][1]
                    errors.append(
                        f"[{file_path.name}] Identifiant dupliqué '{entity_id}' (déjà défini dans {prev_path.name})"
                    )
                else:
                    entities[entity_id] = (folder, file_path, data)
    return entities, errors


def check_references_and_hierarchy(entities: dict[str, tuple[str, Path, dict]]) -> list[str]:
    """Vérifie l'existence des références, la cohérence hiérarchique et les séquences."""
    errors: list[str] = []

    for entity_id, (folder, path, data) in entities.items():
        if folder == "worlds":
            for ch_id in data.get("chapters", []):
                if ch_id not in entities:
                    errors.append(f"[{path.name}] Chapitre référencé inexistant : '{ch_id}'")
                elif entities[ch_id][2].get("world_id") != entity_id:
                    errors.append(f"[{path.name}] Incohérence hiérarchique : '{ch_id}' ne pointe pas vers '{entity_id}'")

        elif folder == "chapters":
            w_id = data.get("world_id")
            if w_id not in entities:
                errors.append(f"[{path.name}] Monde parent inexistant : '{w_id}'")
            for l_id in data.get("lessons", []):
                if l_id not in entities:
                    errors.append(f"[{path.name}] Leçon référencée inexistante : '{l_id}'")
                elif entities[l_id][2].get("chapter_id") != entity_id:
                    errors.append(f"[{path.name}] Incohérence hiérarchique : '{l_id}' ne pointe pas vers '{entity_id}'")

        elif folder == "lessons":
            ch_id = data.get("chapter_id")
            if ch_id not in entities:
                errors.append(f"[{path.name}] Chapitre parent inexistant : '{ch_id}'")
            for item in data.get("sequence", []):
                ref_id = item.get("ref_id")
                kind = item.get("kind")
                if ref_id not in entities:
                    errors.append(f"[{path.name}] Élément de séquence inexistant : '{ref_id}'")
                else:
                    expected_folder = "units" if kind == "unit" else "activities"
                    if entities[ref_id][0] != expected_folder:
                        errors.append(f"[{path.name}] Type incohérent pour '{ref_id}' (attendu {expected_folder})")
            for pre in data.get("prerequisites", []):
                if pre.get("target_id") not in entities:
                    errors.append(f"[{path.name}] Prérequis inexistant : '{pre.get('target_id')}'")

        elif folder in ("units", "activities"):
            for dep in data.get("dependencies", []):
                if dep.get("target_id") not in entities:
                    errors.append(f"[{path.name}] Dépendance inexistante : '{dep.get('target_id')}'")
    return errors


def check_quiz_indices(entities: dict[str, tuple[str, Path, dict]]) -> list[str]:
    """Vérifie que les indices de réponses des quiz sont dans les bornes des options."""
    errors: list[str] = []
    for entity_id, (folder, path, data) in entities.items():
        if folder == "activities" and data.get("type") == "quiz":
            for idx, q in enumerate(data.get("payload", {}).get("questions", [])):
                n_opts = len(q.get("options", []))
                for ans in q.get("correct_indices", []):
                    if not (0 <= ans < n_opts):
                        errors.append(
                            f"[{path.name}] Question {idx + 1} : indice {ans} hors limites (0..{n_opts - 1})"
                        )
    return errors


def check_prerequisite_cycles(entities: dict[str, tuple[str, Path, dict]]) -> list[str]:
    """Détecte les cycles dans les dépendances de type 'required' par DFS."""
    graph: dict[str, list[str]] = {}
    for entity_id, (folder, _, data) in entities.items():
        reqs = []
        for item in data.get("prerequisites", []) + data.get("dependencies", []):
            if item.get("relation_type") == "required":
                reqs.append(item.get("target_id"))
        graph[entity_id] = reqs

    state: dict[str, int] = {}  # 0=unvisited, 1=visiting, 2=visited
    errors: list[str] = []

    def dfs(node: str, stack: list[str]) -> None:
        state[node] = 1
        for nxt in graph.get(node, []):
            if nxt not in graph:
                continue
            if state.get(nxt, 0) == 1:
                cycle = " -> ".join(stack[stack.index(nxt):] + [nxt])
                errors.append(f"Cycle détecté dans les prérequis 'required' : {cycle}")
            elif state.get(nxt, 0) == 0:
                dfs(nxt, stack + [nxt])
        state[node] = 2

    for node in graph:
        if state.get(node, 0) == 0:
            dfs(node, [node])
    return errors


def validate_content_tree(content_dir: Path, schema_dir: Path) -> list[str]:
    """Exécute la validation complète (individuelle + inter-fichiers) et retourne les erreurs."""
    schemas, registry = load_schemas(schema_dir)
    entities, errors = load_and_validate_files(content_dir, schemas, registry)
    errors.extend(check_references_and_hierarchy(entities))
    errors.extend(check_quiz_indices(entities))
    errors.extend(check_prerequisite_cycles(entities))
    return errors


if __name__ == "__main__":
    base = Path(__file__).resolve().parents[2]
    errs = validate_content_tree(base / "content" / "processed", base / "content" / "schemas")
    if errs:
        print(f"ÉCHEC : {len(errs)} erreur(s) détectée(s) :")
        for e in errs:
            print(" -", e)
        raise SystemExit(1)
    print("SUCCÈS : Tous les contenus et références inter-fichiers sont valides.")
