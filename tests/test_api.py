"""Tests de l'API REST FastAPI DATA QUEST."""

import sys
import unittest
from pathlib import Path
from fastapi.testclient import TestClient

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE / "src"))

from api.main import app


class TestDataQuestAPI(unittest.TestCase):
    def setUp(self) -> None:
        self.client = TestClient(app)

    def test_health(self) -> None:
        r = self.client.get("/health")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json(), {"status": "ok"})

    def test_docs_accessible(self) -> None:
        self.assertEqual(self.client.get("/docs").status_code, 200)
        self.assertEqual(self.client.get("/redoc").status_code, 200)
        self.assertEqual(self.client.get("/openapi.json").status_code, 200)

    def test_worlds_and_chapters(self) -> None:
        r = self.client.get("/api/v1/worlds")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()[0]["id"], "W-07")

        r_one = self.client.get("/api/v1/worlds/W-07")
        self.assertEqual(r_one.status_code, 200)

        r_404 = self.client.get("/api/v1/worlds/W-99")
        self.assertEqual(r_404.status_code, 404)
        self.assertEqual(r_404.json()["error"]["code"], "RESOURCE_NOT_FOUND")

        r_ch = self.client.get("/api/v1/worlds/W-07/chapters")
        self.assertEqual(r_ch.status_code, 200)
        self.assertEqual(r_ch.json()[0]["id"], "CH-07-01")

    def test_chapters_and_lessons(self) -> None:
        self.assertEqual(self.client.get("/api/v1/chapters/CH-07-01").status_code, 200)
        r_l = self.client.get("/api/v1/chapters/CH-07-01/lessons")
        self.assertEqual(r_l.status_code, 200)
        self.assertEqual(len(r_l.json()), 4)

    def test_lesson_and_ordered_content(self) -> None:
        self.assertEqual(self.client.get("/api/v1/lessons/L-07-01-01").status_code, 200)
        r_c = self.client.get("/api/v1/lessons/L-07-01-01/content")
        self.assertEqual(r_c.status_code, 200)
        ids = [item["data"]["id"] for item in r_c.json()["items"]]
        self.assertEqual(ids, ["U-ACP-01", "A-ACP-01", "U-ACP-02", "U-ACP-03", "U-ACP-04", "A-ACP-02"])

    def test_units_and_activities(self) -> None:
        self.assertEqual(self.client.get("/api/v1/units/U-ACP-03").status_code, 200)
        self.assertEqual(self.client.get("/api/v1/units/U-ACP-03/prerequisites").status_code, 200)
        r_src = self.client.get("/api/v1/units/U-ACP-03/sources")
        self.assertEqual(r_src.status_code, 200)
        self.assertEqual(r_src.json()[0]["document"], "02-acp.pdf")
        self.assertEqual(self.client.get("/api/v1/activities/A-ACP-06").status_code, 200)


if __name__ == "__main__":
    unittest.main(verbosity=2)
