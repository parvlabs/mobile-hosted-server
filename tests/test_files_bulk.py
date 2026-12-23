import os
import shutil
import unittest
import api


class TestFilesSearchAndBulk(unittest.TestCase):
    def setUp(self):
        self.client = api.app.test_client()
        self.headers = {"Authorization": f"Bearer {api.API_TOKEN}"}
        self.test_dir = os.path.join(api.FILE_ROOT, "_unit_test_files")
        self.move_dir = os.path.join(api.FILE_ROOT, "_unit_test_moved")
        os.makedirs(self.test_dir, exist_ok=True)
        os.makedirs(self.move_dir, exist_ok=True)
        with open(os.path.join(self.test_dir, "sample_doc.md"), "w", encoding="utf-8") as f:
            f.write("# Sample\n")
        with open(os.path.join(self.test_dir, "sample_note.txt"), "w", encoding="utf-8") as f:
            f.write("hello\n")

    def tearDown(self):
        shutil.rmtree(self.test_dir, ignore_errors=True)
        shutil.rmtree(self.move_dir, ignore_errors=True)

    def test_recursive_search(self):
        res = self.client.get("/api/files/search?q=sample_doc", headers=self.headers)
        self.assertEqual(res.status_code, 200)
        results = res.get_json().get("results", [])
        self.assertTrue(any(r.get("name") == "sample_doc.md" for r in results))

    def test_bulk_zip_and_missing_guard(self):
        res = self.client.get(
            "/api/files/bulk-zip?paths=_unit_test_files/sample_doc.md",
            headers=self.headers,
        )
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.mimetype, "application/zip")
        res.close()

        res_missing = self.client.get(
            "/api/files/bulk-zip?paths=_unit_test_files/does_not_exist.txt",
            headers=self.headers,
        )
        self.assertEqual(res_missing.status_code, 404)

    def test_bulk_move_and_permanent_delete(self):
        res_move = self.client.post("/api/files/bulk-move", headers=self.headers, json={
            "paths": ["_unit_test_files/sample_note.txt"],
            "dest_dir": "_unit_test_moved",
        })
        self.assertEqual(res_move.status_code, 200)
        self.assertTrue(os.path.exists(os.path.join(self.move_dir, "sample_note.txt")))

        res_del = self.client.post("/api/files/bulk-delete", headers=self.headers, json={
            "paths": ["_unit_test_moved/sample_note.txt"],
            "permanent": True,
        })
        self.assertEqual(res_del.status_code, 200)
        self.assertEqual(res_del.get_json().get("deleted_count"), 1)


if __name__ == "__main__":
    unittest.main()
