import unittest
from metricon import COHORTS, fixture
from programming import (SUB_BOUNDS, VIEW_BOUNDS, tier, milestone_events, season_fixture, html_preview,
                         snapshot, fixture_catalog, rotate, boards, compare_communities, report)

NOW = "2026-01-04T00:00:00Z"

class ProgrammingTests(unittest.TestCase):
    def test_tier_boundaries(self):
        self.assertEqual([tier(n, SUB_BOUNDS) for n in (None, 0, 999, 1000, 10000, 10000000)],
                         [None, 0, 3, 4, 7, 16])
        self.assertEqual(len(SUB_BOUNDS) + 1, 20)
        self.assertEqual(tier(100000, VIEW_BOUNDS), 3)
        with self.assertRaises(ValueError): tier(True, SUB_BOUNDS)

    def test_milestones(self):
        values = list(enumerate([900, 1000, None, 1000, 1100, 900, 1000, 1000]))
        self.assertEqual(milestone_events(values, SUB_BOUNDS),
                         [dict(date=4, from_level=3, to_level=4)])

    def test_independent_measures_and_decreases(self):
        d = fixture()
        rows = [r for r in d["observations"] if r["id"] == "fiction-channel-0-0"]
        rows[-1]["counts"]["views"] = 10
        before = report(d, "2026-01-03T00:00:00Z")
        after = report(d, NOW)
        ident = "fiction-channel-0-0"
        self.assertEqual(before["subscriber_levels"][ident]["level"],
                         after["subscriber_levels"][ident]["level"])
        self.assertLess(after["lifetime_view_bands"][ident], before["lifetime_view_bands"][ident])
        self.assertEqual(after["channel_counts"][ident]["lifetime_views"], 10)
        self.assertNotIn(ident, [x["channel"] for x in after["leaderboards"][COHORTS[0]]["daily_views"]])

    def test_initial_high_not_a_crossing(self):
        self.assertEqual(milestone_events(list(enumerate([10000, 11000])), SUB_BOUNDS), [])

    def test_rotation(self):
        d = fixture(); s = snapshot(d, NOW); c = fixture_catalog(d)
        first = rotate(c, s, {}, NOW, 2)
        self.assertEqual(first, rotate(c, s, {}, NOW, 2))
        self.assertTrue(all(len(v)==2 for v in first.values()))
        ledger = {i: NOW for picks in first.values() for i in picks}
        second = rotate(c, s, ledger, NOW, 2)
        self.assertTrue(all(len(v)==1 for v in second.values()))
        self.assertFalse(set(ledger) & {i for picks in second.values() for i in picks})

    def test_future_ledger_rejected(self):
        d=fixture(); c=fixture_catalog(d)
        with self.assertRaises(ValueError):
            rotate(c, snapshot(d,NOW), {next(iter(c)):"2026-02-01T00:00:00Z"}, NOW)

    def test_hidden_subscribers_excluded(self):
        s=snapshot(fixture(),NOW)
        self.assertEqual(len(boards(s,"subscribers")),6)
        self.assertEqual(len(boards(s,"lifetime_views")),9)

    def test_ties_and_zero(self):
        s={str(i):dict(fresh=True, cohort=COHORTS[0], daily_views=v)
           for i,v in enumerate([10,10,0,None])}
        self.assertEqual([r["rank"] for r in boards(s,"daily_views")],[1,1,3])

    def test_comparison_and_staleness(self):
        s=snapshot(fixture(),NOW)
        self.assertEqual([r["eligible"] for r in compare_communities(s)],[3,3,3])
        stale=snapshot(fixture(),"2026-01-05T00:00:00Z")
        self.assertEqual(boards(stale,"daily_views"),[])
        self.assertTrue(all(not v for v in rotate(fixture_catalog(fixture()),stale,{},NOW).values()))

    def test_report_is_offline(self):
        r=report(fixture(),NOW)
        self.assertFalse(r["publication_enabled"])
        self.assertEqual(len(r["leaderboards"]),3)

    def test_full_season(self):
        r = report(season_fixture(), NOW)
        self.assertEqual([c["observed"] for c in r["communities"]], [20, 20, 20])
        self.assertEqual([len(r["leaderboards"][c]["subscribers"]) for c in COHORTS],
                         [19, 19, 19])
        self.assertTrue(any(x["milestones"] for x in r["subscriber_levels"].values()))
        self.assertEqual(len({i for v in r["rotation_candidates"].values() for i in v}), 3)
        page = html_preview(r)
        self.assertIn("FICTIONAL DATA", page)
        self.assertIn("Confirmed subscriber milestones", page)
        self.assertIn("24-hour view growth", page)

    def test_rotation_covers_all_eligible_before_repeats(self):
        d = season_fixture(); s = snapshot(d, NOW); catalog = fixture_catalog(d)
        ledger = {}
        for _ in range(20):
            picks = rotate(catalog, s, ledger, NOW)
            chosen = {i for group in picks.values() for i in group}
            self.assertFalse(chosen & ledger.keys())
            ledger.update({i: NOW for i in chosen})
        self.assertEqual(len(ledger), 60)

if __name__ == "__main__":
    unittest.main()
