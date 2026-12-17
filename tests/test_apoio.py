import json
import os
import sys
import threading
import unittest
import urllib.request
import urllib.error

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from apoio_saude.core import chart_svg, demo, support
from apoio_saude.server import make_server
from apoio_saude.web import DICTS, PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTest(unittest.TestCase):
    def test_demo_deterministic_known_ranking(self):
        r = demo()
        self.assertEqual(r, demo())
        self.assertEqual(r["loadIndex"], 61.5)
        self.assertEqual(r["band"], "heavy")
        self.assertEqual([s["id"] for s in r["strategies"]],
                         ["breathing", "grounding", "professional",
                          "sleep_winddown", "walk", "small_steps"])
        self.assertEqual(r["strategies"][0]["score"], 86)

    def test_professional_rises_with_high_stress(self):
        r = support({"stress": 10, "overwhelm": 9, "sleepQuality": 2, "energy": 2,
                     "socialSupport": 2, "minutesAvailable": 60})
        ids = [s["id"] for s in r["strategies"]]
        self.assertIn("professional", ids[:3])
        self.assertEqual(r["band"], "very_heavy")

    def test_preferences_and_fits(self):
        r = support({"stress": 3, "overwhelm": 2, "sleepQuality": 8, "energy": 7,
                     "socialSupport": 8, "minutesAvailable": 5,
                     "preferences": ["writing"]})
        journal = [s for s in r["strategies"] if s["id"] == "journal"]
        self.assertTrue(journal and not journal[0]["fits"])  # 10 min > 5 available
        self.assertEqual(r["band"], "light")

    def test_validation(self):
        base = {"stress": 5, "overwhelm": 5, "sleepQuality": 5, "energy": 5,
                "socialSupport": 5, "minutesAvailable": 10}
        for bad in ({**base, "stress": 11}, {**base, "minutesAvailable": 0},
                    {**base, "preferences": ["x"]}, {"stress": 5}, "nope"):
            with self.assertRaises(ValueError):
                support(bad)

    def test_chart_deterministic(self):
        svg = chart_svg()
        self.assertEqual(svg, chart_svg())
        self.assertIn("ARA 1118", svg)
        self.assertIn("breathing", svg)


class ServerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = make_server(0)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def url(self, path):
        return f"http://127.0.0.1:{self.port}{path}"

    def test_health_demo_page(self):
        with urllib.request.urlopen(self.url("/api/health")) as r:
            self.assertEqual(json.load(r),
                             {"ok": True, "agente": "ara1118", "porta": 11180})
        with urllib.request.urlopen(self.url("/api/demo")) as r:
            self.assertEqual(json.load(r)["loadIndex"], 61.5)
        with urllib.request.urlopen(self.url("/")) as r:
            html = r.read().decode()
        self.assertIn('data-lang="es"', html)

    def test_post_support_and_400(self):
        body = json.dumps({"stress": 5, "overwhelm": 5, "sleepQuality": 5,
                           "energy": 5, "socialSupport": 5,
                           "minutesAvailable": 10}).encode()
        req = urllib.request.Request(self.url("/api/support"), data=body,
                                     headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req) as r:
            self.assertEqual(len(json.load(r)["strategies"]), 6)
        bad = urllib.request.Request(self.url("/api/support"), data=b"{nope",
                                     headers={"Content-Type": "application/json"})
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(bad)
        self.assertEqual(ctx.exception.code, 400)


class I18nTest(unittest.TestCase):
    def test_dicts_same_keys_nonempty(self):
        en = sorted(DICTS["en"])
        self.assertEqual(sorted(DICTS["pt"]), en)
        self.assertEqual(sorted(DICTS["es"]), en)
        for lang in ("en", "pt", "es"):
            for k, v in DICTS[lang].items():
                self.assertTrue(v.strip(), f"{lang}.{k} empty")

    def test_crisis_all_languages(self):
        self.assertIn("emergency", DICTS["en"]["crisis"])
        self.assertIn("emergência", DICTS["pt"]["crisis"])
        self.assertIn("emergencia", DICTS["es"]["crisis"])

    def test_page_selector_default_localstorage_no_cdn(self):
        for lang in ("en", "pt", "es"):
            self.assertIn(f'data-lang="{lang}"', PAGE)
        self.assertIn('localStorage.getItem("ara1118-lang") || "en"', PAGE)
        self.assertIn('localStorage.setItem("ara1118-lang"', PAGE)
        self.assertIn('<html lang="en">', PAGE)
        import re
        self.assertIsNone(re.search(r"https?://(?!127\.0\.0\.1)", PAGE))

    def test_readmes_link_each_other(self):
        files = ["README.md", "README.pt-BR.md", "README.es.md"]
        for f in files:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                text = fh.read()
            for other in files:
                if other != f:
                    self.assertIn(other, text[:1200], f"{f} must link {other}")
            self.assertIn("assets/demo.gif", text)
            self.assertIn("127.0.0.1:11180", text)


if __name__ == "__main__":
    unittest.main()
