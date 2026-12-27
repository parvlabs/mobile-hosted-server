import unittest
import api


class TestSecurityGuards(unittest.TestCase):
    def setUp(self):
        self.client = api.app.test_client()
        self.headers = {"Authorization": f"Bearer {api.API_TOKEN}"}

    def test_protected_routes_reject_unauthenticated_requests(self):
        for route in ("/api/files", "/api/notes", "/api/rclone/status"):
            res = self.client.get(route)
            self.assertEqual(res.status_code, 401, f"Expected 401 for {route}")

    def test_path_traversal_is_blocked(self):
        res_files = self.client.get("/api/files?path=../../etc", headers=self.headers)
        self.assertEqual(res_files.status_code, 400)

        res_search = self.client.get("/api/files/search?q=token&path=../..", headers=self.headers)
        self.assertEqual(res_search.status_code, 400)

        res_site = self.client.get("/site/../../api.py")
        self.assertIn(res_site.status_code, (400, 404))


if __name__ == "__main__":
    unittest.main()
