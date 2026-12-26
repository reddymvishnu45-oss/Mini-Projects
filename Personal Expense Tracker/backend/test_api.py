"""Run: python -m unittest -v test_api (requires httpx)."""
import tempfile
import unittest
from pathlib import Path
from fastapi.testclient import TestClient
import main


class ExpenseTests(unittest.TestCase):
    def test_crud_and_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            old_path = main.DB_PATH
            main.DB_PATH = Path(tmp) / "test.db"
            try:
                with TestClient(main.app) as client:
                    self.assertEqual(client.get("/api/health").json(), {"status": "ok"})
                    self.assertEqual(client.get("/api/expenses").json(), [])
                    payload = {"title": "Lunch", "amount": "120.35", "category": "food", "date": "2026-12-26"}
                    created = client.post("/api/expenses", json=payload)
                    self.assertEqual(created.status_code, 201)
                    item = created.json()
                    self.assertEqual(item["amount"], "120.35")
                    self.assertEqual(item["category"], "Food")
                    path = f"/api/expenses/{item['id']}"
                    self.assertEqual(client.get("/api/expenses").json(), [item])
                    updated = client.put(path, json={**payload, "amount": "25.01", "title": "Tea"})
                    self.assertEqual(updated.status_code, 200)
                    self.assertEqual(updated.json()["amount"], "25.01")
                    for invalid in [{"amount": "0"}, {"amount": "-1"}, {"amount": "1.005"}, {"date": "invalid"}, {"title": "  "}]:
                        self.assertEqual(client.post("/api/expenses", json={**payload, **invalid}).status_code, 422)
                    self.assertEqual(client.put("/api/expenses/999", json=payload).status_code, 404)
                    self.assertEqual(client.delete(path).status_code, 204)
                    self.assertEqual(client.delete(path).status_code, 404)
                    self.assertEqual(client.get("/api/expenses").json(), [])
            finally:
                main.DB_PATH = old_path


if __name__ == "__main__":
    unittest.main()
