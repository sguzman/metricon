import unittest
from forecast_fixture import evaluate


class FixtureForecastTests(unittest.TestCase):
    def test_real_project_fixture_is_evaluated(self):
        report=evaluate()
        self.assertEqual(report["mode"],"fictional_fixture")
        self.assertEqual(report["entities"],18)
        self.assertEqual(len(report["results"]),45)
        views=[r for r in report["results"] if r["metric"]=="views"]
        self.assertEqual(len(views),18)
        for row in views:
            self.assertEqual({s["n"] for s in row["scores"].values()},{2})
            self.assertEqual(row["scores"]["trend"]["mae"],0)
            self.assertEqual(row["interval_targets"],1)
        self.assertEqual(report,evaluate())

    def test_hidden_subscribers_are_not_zero_filled(self):
        rows=[r for r in evaluate()["results"] if r["metric"]=="subscribers"]
        self.assertTrue(any(r["scores"]["last"]["n"]==0 for r in rows))
        self.assertTrue(any(r["scores"]["last"]["n"]>0 for r in rows))


if __name__ == "__main__":
    unittest.main()
