import json, os, re, sys, threading, unittest, urllib.request
from http.server import HTTPServer
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from lab_saneamento.core import (chart_svg, compare, demo_scenario,
                                 demo_scenarios, simulate)
from lab_saneamento.server import Handler
from lab_saneamento.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestSanitation(unittest.TestCase):
    def test_demo_balanced(self):
        r = simulate(demo_scenario())
        self.assertEqual(r["water_coverage_pct"], 98.0)
        self.assertEqual(r["sewage_coverage_pct"], 98.0)
        self.assertEqual(r["losses_pct"], 25.0)
        self.assertEqual(r["score"], 93.4)
        self.assertEqual(r["unserved_sewage_people"], 2400)
        self.assertGreater(r["water_saved_ml_day"], 0)
        self.assertEqual(len(r["projection"]), 11)
    def test_zero_investment_no_progress(self):
        r = simulate(dict(demo_scenario(), investment_million_per_year=0))
        self.assertEqual(r["progress_pct"], 0.0)
        self.assertEqual(r["sewage_coverage_pct"], 64.0)
        self.assertEqual(r["losses_pct"], 38.0)
        self.assertGreater(r["funding_gap_million"], 0)
    def test_more_investment_helps(self):
        low = simulate(dict(demo_scenario(), investment_million_per_year=4))
        high = simulate(dict(demo_scenario(), investment_million_per_year=18))
        self.assertLess(low["score"], high["score"])
        self.assertLess(low["sewage_coverage_pct"], high["sewage_coverage_pct"])
        self.assertGreater(low["losses_pct"], high["losses_pct"])
    def test_compare_and_projection_monotonic(self):
        c = compare(demo_scenarios())
        self.assertEqual(c["best"], "Accelerated")
        self.assertEqual(len(c["scenarios"]), 3)
        proj = simulate(demo_scenario())["projection"]
        vals = [p["sewage_coverage_pct"] for p in proj]
        self.assertEqual(vals, sorted(vals))
    def test_errors(self):
        with self.assertRaises(ValueError): simulate({})
        with self.assertRaises(ValueError):
            simulate(dict(demo_scenario(), population=0))
        with self.assertRaises(ValueError):
            simulate(dict(demo_scenario(), losses_pct=120))
        with self.assertRaises(ValueError): compare([])
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("Balanced", chart_svg())
    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1094-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       'type="range"']:
            self.assertIn(needle, PAGE)
        m = re.search(r"\ben:\{(.+?)\},\npt:\{(.+?)\},\nes:\{(.+?)\}\};", PAGE, re.S)
        self.assertIsNotNone(m)
        keysets = [set(re.findall(r'(?<![A-Za-z])(\w+):"', g)) for g in m.groups()]
        self.assertEqual(keysets[0], keysets[1])
        self.assertEqual(keysets[0], keysets[2])
        self.assertGreaterEqual(len(keysets[0]), 25)
    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.pt-BR.md", "README.es.md", "assets/demo.gif",
                         "assets/print.png", "assets/grafico.svg", "10940"]:
                self.assertIn(link, txt, f)
    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/cenario.json"), encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertEqual(compare(data["scenarios"])["best"], "Accelerated")
    def test_api(self):
        srv = HTTPServer(("127.0.0.1", 0), Handler)
        port = srv.server_address[1]
        t = threading.Thread(target=srv.serve_forever, daemon=True); t.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                self.assertEqual(json.load(r),
                                 {"ok": True, "agente": "ara1094", "porta": 10940})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(json.load(r)["best"], "Accelerated")
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/simular",
                data=json.dumps(demo_scenario()).encode(),
                headers={"Content-Type": "application/json"}, method="POST")
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r)["score"], 93.4)
        finally:
            srv.shutdown()

if __name__ == "__main__":
    unittest.main()
