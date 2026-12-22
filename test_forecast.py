import unittest
from forecast import predict, backtest, interval, compare, interval_backtest


class ForecastTests(unittest.TestCase):
    def test_baselines(self):
        self.assertEqual(predict([10, 20, 30]), 30)
        self.assertEqual(predict([10, 20, 30], "mean"), 20)
        self.assertEqual(predict([10, 20, 30], "trend"), 40)
        self.assertEqual(predict([30, 15, 0], "trend"), 0)

    def test_missing_and_invalid(self):
        self.assertIsNone(predict([1, None]))
        self.assertIsNone(predict([1, None, 3], "trend"))
        for bad in ([float("nan")], [-1], [True], [float("inf")]):
            with self.assertRaises(ValueError):
                predict(bad)
        with self.assertRaises(ValueError):
            backtest([], "invalid")

    def test_walk_forward(self):
        rows=backtest([10, 20, 30, 999], "trend")
        self.assertEqual(rows[0]["index"], 3)
        self.assertEqual(rows[0]["forecast"], 40)
        self.assertEqual(backtest([10, 20, 30, 40], "trend")[0]["forecast"], 40)

    def test_common_targets(self):
        scores=compare([10, 20, 30, 40, 50])
        self.assertEqual({s["n"] for s in scores.values()}, {2})
        self.assertEqual(scores["trend"]["mae"], 0)
        self.assertIsNone(compare([])["last"]["mae"])

    def test_intervals(self):
        self.assertIsNone(interval([1,2,3]))
        result=interval(list(range(10,21)), "trend")
        self.assertEqual((result["point"],result["lower"],result["upper"]),(21,21,21))
        with self.assertRaises(ValueError):
            interval([1,2], coverage=1)

    def test_interval_evaluation_uses_past_only(self):
        values=[10,10,10,10,100]
        rows=interval_backtest(values,minimum=2)
        self.assertEqual(rows[0]["index"],3)
        self.assertTrue(rows[0]["covered"])
        self.assertFalse(rows[-1]["covered"])
        self.assertEqual(rows[:-1],interval_backtest(values[:-1],minimum=2))


if __name__ == "__main__":
    unittest.main()
