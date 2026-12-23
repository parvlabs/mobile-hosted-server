import unittest
import api


class TestNotesPastebin(unittest.TestCase):
    def setUp(self):
        self.client = api.app.test_client()
        self.headers = {"Authorization": f"Bearer {api.API_TOKEN}"}
        self.created_ids = []

    def tearDown(self):
        for nid in self.created_ids:
            self.client.delete(f"/api/notes/{nid}", headers=self.headers)

    def test_notes_crud_lifecycle(self):
        res = self.client.post("/api/notes", headers=self.headers, json={
            "title": "Unit Test Note",
            "content": "print('hello')",
            "type": "code",
            "tags": ["unit", "test"],
            "pinned": True,
        })
        self.assertEqual(res.status_code, 200)
        note_id = res.get_json().get("note_id")
        self.assertTrue(note_id)
        self.created_ids.append(note_id)

        res_list = self.client.get("/api/notes", headers=self.headers)
        self.assertEqual(res_list.status_code, 200)
        notes = res_list.get_json().get("notes", [])
        self.assertTrue(any(n.get("id") == note_id for n in notes))

        res_del = self.client.delete(f"/api/notes/{note_id}", headers=self.headers)
        self.assertEqual(res_del.status_code, 200)
        self.created_ids.remove(note_id)


if __name__ == "__main__":
    unittest.main()
