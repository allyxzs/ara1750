import json, os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from surf_log.core import analyze, board_for, chart_svg, classify, demo_input, score_session
from surf_log.web import PAGE
ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestSurf(unittest.TestCase):
    def test_demo(self):
        r = analyze(demo_input())
        self.assertEqual(r["count"], 6)
        self.assertEqual(r["waves"], 79)
        self.assertEqual(r["best_score"], 96)
        self.assertEqual(r["sessions"][2]["spot"], "Ponta Verde")
        self.assertEqual(r["board"], "shortboard")
        self.assertGreaterEqual(r["epic_days"], 1)
    def test_score_model(self):
        good = {"spot": "X", "swell_m": 1.5, "period_s": 12, "wind_kmh": 5, "wind": "offshore", "tide": "mid", "waves": 10}
        bad = {"spot": "X", "swell_m": 0.4, "period_s": 6, "wind_kmh": 35, "wind": "onshore", "tide": "high", "waves": 2}
        self.assertGreater(score_session(good), 85)
        self.assertLess(score_session(bad), 45)
        self.assertEqual(classify(90), "epic"); self.assertEqual(classify(70), "good")
        self.assertEqual(classify(50), "fair"); self.assertEqual(classify(10), "poor")
    def test_board(self):
        self.assertEqual(board_for(0.5), "longboard")
        self.assertEqual(board_for(1.0), "fish")
        self.assertEqual(board_for(1.8), "shortboard")
        self.assertEqual(board_for(3.0), "stepup")
    def test_spot_averages(self):
        r = analyze(demo_input())
        self.assertEqual(set(r["spot_avg"]), {"Praia do Farol", "Ponta Verde", "Baía Serena"})
        self.assertIn(r["trend"], {"up", "down", "flat"})
    def test_errors(self):
        with self.assertRaises(ValueError): analyze({"sessions": []})
        with self.assertRaises(ValueError):
            analyze({"sessions": [{"spot": "X", "swell_m": 1, "period_s": 9, "wind_kmh": 5, "wind": "sideways", "tide": "mid"}]})
        with self.assertRaises(ValueError):
            analyze({"sessions": [{"spot": "X", "swell_m": 99, "period_s": 9, "wind_kmh": 5, "wind": "cross", "tide": "mid"}]})
    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/sessoes.json"), encoding="utf-8") as fh:
            self.assertEqual(analyze(json.load(fh))["count"], 6)

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("<svg", chart_svg())
    def test_trilingual_page(self):
        for needle in ['"en":', '"pt":', '"es":', "localStorage", "ara1750-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(needle, PAGE)
        import json as _j, re as _re
        start = PAGE.index("const I18N = ") + len("const I18N = ")
        d, _ = _j.JSONDecoder().raw_decode(PAGE[start:])
        self.assertEqual(set(d["en"]), set(d["pt"]))
        self.assertEqual(set(d["en"]), set(d["es"]))
        self.assertGreater(len(d["en"]), 20)
    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.pt-BR.md", "README.es.md", "assets/demo.gif", "assets/print.png"]:
                self.assertIn(link, txt, f)

if __name__ == "__main__":
    unittest.main()
