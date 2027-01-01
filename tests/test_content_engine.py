"""Tests automatisés du moteur de contenu pédagogique DATA QUEST."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE / "src"))

from content_engine import (
    ContentEngine,
    ContentLoadError,
    ContentValidationError,
    EntityNotFoundError,
    UnsupportedContentTypeError,
)
from content_engine.interpreter import ContentInterpreter
from content_engine.loader import ContentLoader

CONTENT_DIR = BASE / "content" / "processed"
SCHEMA_DIR = BASE / "content" / "schemas"


class TestContentEngine(unittest.TestCase):
    def setUp(self) -> None:
        self.engine = ContentEngine(CONTENT_DIR, SCHEMA_DIR, validate=True)

    def test_load_real_acp_chapter(self) -> None:
        worlds = self.engine.get_worlds()
        self.assertEqual(len(worlds), 1)
        self.assertEqual(worlds[0]["id"], "W-07")

        chapters = self.engine.get_chapters("W-07")
        self.assertEqual(len(chapters), 1)
        self.assertEqual(chapters[0]["id"], "CH-07-01")

        lessons = self.engine.get_lessons("CH-07-01")
        self.assertEqual([l["id"] for l in lessons], ["L-07-01-01", "L-07-01-02", "L-07-01-03", "L-07-01-04"])

    def test_lesson_content_order_and_types(self) -> None:
        l1 = self.engine.get_lesson_content("L-07-01-01")
        self.assertEqual([item.id for item in l1.items], ["U-ACP-01", "A-ACP-01", "U-ACP-02", "U-ACP-03", "U-ACP-04", "A-ACP-02"])

        formula = self.engine.get_unit("U-ACP-03")
        self.assertEqual(formula.type, "formula")
        self.assertIn("latex", formula.content)

        code = self.engine.get_unit("U-ACP-09")
        self.assertEqual(code.type, "code")
        self.assertEqual(code.content["language"], "python")

        viz = self.engine.get_unit("U-ACP-07")
        self.assertEqual(viz.type, "visualization")

    def test_sources_and_prerequisites(self) -> None:
        sources = self.engine.get_unit_sources("U-ACP-03")
        self.assertEqual(sources[0]["document"], "02-acp.pdf")
        self.assertEqual(self.engine.get_unit_prerequisites("U-ACP-01"), [])

    def test_entity_not_found(self) -> None:
        with self.assertRaises(EntityNotFoundError):
            self.engine.get_world("W-99")
        with self.assertRaises(EntityNotFoundError):
            self.engine.get_unit("U-UNKNOWN-01")

    def test_loader_errors(self) -> None:
        loader = ContentLoader(CONTENT_DIR)
        with self.assertRaises(ContentLoadError):
            loader.load_file(CONTENT_DIR / "inexistant.json")
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.json"
            bad.write_text("{invalid", encoding="utf-8")
            with self.assertRaises(ContentLoadError):
                loader.load_file(bad)

    def test_interpreter_unsupported_type(self) -> None:
        interp = ContentInterpreter()
        with self.assertRaises(UnsupportedContentTypeError):
            interp.interpret_unit({"id": "U-X-01", "type": "video", "title_fr": "X", "objectives": ["O"], "sources": [], "payload": {}})

    def test_validation_error_on_invalid_tree(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ContentValidationError):
                # Dossier vide sans les entités attendues -> ok, mais si on met un JSON invalide :
                u_dir = Path(tmp) / "units"
                u_dir.mkdir()
                (u_dir / "bad.json").write_text(json.dumps({"id": "BAD"}), encoding="utf-8")
                ContentEngine(Path(tmp), SCHEMA_DIR, validate=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
