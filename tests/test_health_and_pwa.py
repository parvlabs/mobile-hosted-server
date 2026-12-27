import unittest
import api


class TestHealthAndPWA(unittest.TestCase):
    def setUp(self):
        self.client = api.app.test_client()

    def test_health_endpoint(self):
        res = self.client.get("/api/health")
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertEqual(data.get("status"), "ok")
        self.assertIn("uptime_seconds", data)
        self.assertIn("timestamp", data)

    def test_version_endpoint(self):
        res = self.client.get("/api/version")
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertEqual(data.get("name"), "Mobile Hosted Server")
        self.assertIn("version", data)
        self.assertIn("python", data)
        self.assertEqual(res.headers.get("X-Robots-Tag"), "noindex, nofollow")

    def test_pwa_manifest(self):
        res = self.client.get("/manifest.json")
        self.assertEqual(res.status_code, 200)
        self.assertIn(b"Mobile Hosted Server", res.data)
        res.close()

    def test_pwa_service_worker(self):
        res = self.client.get("/sw.js")
        self.assertEqual(res.status_code, 200)
        self.assertIn(b"mobile-server", res.data)
        res.close()

    def test_network_ping_structure(self):
        res = self.client.get("/api/network/ping")
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertIn("gateway", data)
        self.assertIn("cloudflare", data)
        self.assertIn("google", data)
        self.assertIn("status", data)


if __name__ == "__main__":
    unittest.main()
