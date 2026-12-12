import copy
import unittest
from metricon import fixture, validate, analyze

AS_OF="2026-01-04T00:00:00Z"
class ObservationTests(unittest.TestCase):
    def test_fixture(self):
        self.assertEqual(fixture(),fixture())
        self.assertEqual(len(validate(fixture())),72)
    def test_duplicate(self):
        d=fixture(); d["observations"].append(copy.deepcopy(d["observations"][0]))
        with self.assertRaisesRegex(ValueError,"duplicate"): validate(d)
    def test_missing_field(self):
        d=fixture(); del d["observations"][0]["counts"]["views"]
        with self.assertRaises(ValueError): validate(d)
    def test_null(self):
        r=analyze(fixture(),AS_OF)
        self.assertTrue(any(x["metrics"].get("subscribers",{}).get("status")=="missing" for x in r["entities"]))
    def test_stale(self):
        r=analyze(fixture(),"2026-01-06T00:00:00Z")
        self.assertTrue(all(x["stale"] for x in r["entities"]))
        self.assertTrue(all(x["mean_channel_view_delta_per_day"] is None for x in r["cohorts"]))
    def test_delta(self):
        r=analyze(fixture(),AS_OF)
        x=next(x for x in r["entities"] if x["id"]=="fiction-channel-0-0")
        self.assertEqual(x["metrics"]["views"]["delta"],100)
        self.assertEqual(x["metrics"]["views"]["per_day"],100)
        self.assertEqual(r["cohorts"][0]["mean_channel_view_delta_per_day"],160)
    def test_future_exclusion(self):
        r=analyze(fixture(),"2026-01-01T00:00:00Z")
        self.assertTrue(all(x["metrics"]["views"]["status"]=="no_baseline" for x in r["entities"]))
    def test_decrease(self):
        d=fixture(); d["observations"][-2]["counts"]["views"]=1
        r=analyze(d,AS_OF)
        x=next(x for x in r["entities"] if x["id"]=="fiction-channel-2-2")
        self.assertEqual(x["metrics"]["views"]["status"],"decrease")
        self.assertIsNone(x["metrics"]["views"]["per_day"])
    def test_reject_live(self):
        d=fixture(); d["mode"]="live"
        with self.assertRaises(ValueError): validate(d)
    def test_boolean_rejected(self):
        d=fixture(); d["observations"][0]["counts"]["views"]=True
        with self.assertRaises(ValueError): validate(d)
    def test_zero_baseline(self):
        d=fixture(); d["observations"][36]["counts"]["views"]=0
        r=analyze(d,AS_OF)
        x=next(x for x in r["entities"] if x["id"]=="fiction-channel-0-0")
        self.assertIsNone(x["metrics"]["views"]["percent"])
    def test_parent(self):
        d=fixture(); d["observations"][1]["channel_id"]="fiction-channel-missing"
        with self.assertRaises(ValueError): validate(d)

if __name__=="__main__": unittest.main()
