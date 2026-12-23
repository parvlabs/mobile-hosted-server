import os
import shutil
import unittest
import api


class TestMultiSiteHosting(unittest.TestCase):
    def setUp(self):
        self.client = api.app.test_client()
        self.headers = {"Authorization": f"Bearer {api.API_TOKEN}"}
        self.test_site = "unit-test-site"
        self.site_dir = os.path.join(api.PUBLIC_HTML_DIR, self.test_site)
        if os.path.exists(self.site_dir):
            shutil.rmtree(self.site_dir, ignore_errors=True)

    def tearDown(self):
        if os.path.exists(self.site_dir):
            shutil.rmtree(self.site_dir, ignore_errors=True)

    def test_list_sites_includes_root(self):
        res = self.client.get("/api/sites")
        self.assertEqual(res.status_code, 200)
        sites = res.get_json().get("sites", [])
        self.assertTrue(any(s.get("is_root") for s in sites))

    def test_create_serve_and_delete_subsite(self):
        res = self.client.post("/api/sites/create", headers=self.headers, json={"name": self.test_site})
        self.assertEqual(res.status_code, 200)
        self.assertTrue(os.path.isdir(self.site_dir))

        res_serve = self.client.get(f"/site/{self.test_site}/")
        self.assertEqual(res_serve.status_code, 200)
        self.assertIn(b"Static Site Active", res_serve.data)
        res_serve.close()

        res_del = self.client.delete(f"/api/sites/{self.test_site}", headers=self.headers)
        self.assertEqual(res_del.status_code, 200)
        self.assertFalse(os.path.exists(self.site_dir))


if __name__ == "__main__":
    unittest.main()
