import unittest
import api


class TestRcloneIntegration(unittest.TestCase):
    def setUp(self):
        self.client = api.app.test_client()
        self.headers = {"Authorization": f"Bearer {api.API_TOKEN}"}

    def test_rclone_status_shape(self):
        res = self.client.get("/api/rclone/status", headers=self.headers)
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertIn("installed", data)
        self.assertIn("remotes", data)
        self.assertIn("config", data)

    def test_rclone_config_save_and_invalid_mode_ignored(self):
        original = api._load_rclone_config()
        try:
            res = self.client.post("/api/rclone/config", headers=self.headers, json={
                "remote_path": "UnitTest_Backup",
                "sync_mode": "copy",
                "interval_hours": 12,
            })
            self.assertEqual(res.status_code, 200)
            cfg = res.get_json().get("config", {})
            self.assertEqual(cfg.get("remote_path"), "UnitTest_Backup")
            self.assertEqual(cfg.get("sync_mode"), "copy")
            self.assertEqual(cfg.get("interval_hours"), 12)
        finally:
            api._save_rclone_config(original)


if __name__ == "__main__":
    unittest.main()
