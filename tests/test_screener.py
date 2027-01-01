import csv
import unittest
from pathlib import Path
from screener import ROOT, load_companies, score, screen

class ScreenTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = load_companies()
        cls.ranked = screen(cls.rows)
    def test_dataset(self):
        self.assertEqual(len(self.rows),22)
        self.assertEqual(len({r["segment"] for r in self.rows}),4)
        self.assertEqual(len({r["company"] for r in self.rows}),22)
        self.assertTrue(all(r["evidence_url"].startswith("https://") for r in self.rows))
    def test_lanes_override_scores(self):
        self.assertEqual(sum(r["priority_eligible"] for r in self.ranked),10)
        self.assertEqual(sum(r["lane"] == "Investment precedents" for r in self.ranked), 3)
        self.assertFalse(any(r["priority_eligible"] for r in self.ranked if r["lane"]!="Diligence queue"))
    def test_components_and_order(self):
        for r in self.ranked:
            self.assertEqual(r["score"],sum(r["components"].values()))
            self.assertGreaterEqual(r["score"],0)
            self.assertLessEqual(r["score"],100)
        maven=next(r for r in self.ranked if r["company"]=="Maven AGI")
        self.assertEqual(maven["components"]["Capital context"],20)
        self.assertEqual(maven["score"],100)
        leads=[r["score"] for r in self.ranked if r["priority_eligible"]]
        self.assertEqual(leads,sorted(leads,reverse=True))
    def test_no_fabricated_finance(self):
        for r in self.rows:
            if not r["capital_amount_usd_m"]:
                self.assertIn(score(r)["Capital context"],(0,5))
    def test_output_integrity(self):
        with (ROOT/"data"/"screened_companies.csv").open() as f:
            out=list(csv.DictReader(f))
        self.assertEqual(len(out),22)
        self.assertTrue((ROOT/"dashboard.html").exists())
        self.assertNotIn("__COMPANY_DATA__",(ROOT/"dashboard.html").read_text())

if __name__=="__main__":
    unittest.main()
