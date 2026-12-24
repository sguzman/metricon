import unittest
from season_simulation import season, simulate
from metricon import validate


class SeasonTests(unittest.TestCase):
    def test_fictional_bounds(self):
        self.assertEqual(len(validate(season(3))), 180)
        with self.assertRaises(ValueError):
            season(1)

    def test_full_coverage_and_cooldown(self):
        result = simulate(42)
        self.assertEqual(result["cooldown_violations"], [])
        self.assertEqual(sum(x["featured"] for x in result["communities"].values()), 60)
        self.assertEqual(sum(result["feature_counts"].values()), 126)
        self.assertTrue(all(x["max_features"] - x["min_features"] <= 1
                            for x in result["communities"].values()))


if __name__ == "__main__":
    unittest.main()
