import copy
import unittest
from editorial import SERIES, generate, digest
from metricon import fixture, analyze

AS_OF="2026-01-04T00:00:00Z"

class EditorialTests(unittest.TestCase):
    def setUp(self):
        self.doc=fixture()
        self.report=analyze(self.doc,AS_OF)

    def test_three_distinct_drafts(self):
        drafts=[generate(self.doc,self.report,s) for s in SERIES]
        self.assertTrue(all(d["status"]=="draft" for d in drafts))
        self.assertEqual(len({d["title"] for d in drafts}),3)
        self.assertEqual(len({tuple(x["role"] for x in d["segments"]) for d in drafts}),3)
        for d in drafts:
            self.assertFalse(d["publication_enabled"])
            self.assertTrue(d["human_review_required"])
            self.assertIn("fictional",d["segments"][0]["narration"].lower())

    def test_determinism_and_hashes(self):
        d=generate(self.doc,self.report,"pulse")
        self.assertEqual(d,generate(self.doc,self.report,"pulse"))
        self.assertEqual(d["observations_sha256"],digest(self.doc))
        self.assertEqual(d["analysis_sha256"],digest(self.report))

    def test_evidence_pointers(self):
        for series in SERIES:
            d=generate(self.doc,self.report,series)
            ids={e["id"] for e in d["evidence"]}
            used={ref for segment in d["segments"] for ref in segment["evidence_ids"]}
            self.assertEqual(ids,used)
            for e in d["evidence"]:
                target=self.report
                for key in e["pointer"].strip("/").split("/"):
                    target=target[int(key)] if isinstance(target,list) else target[key]
                for field in ("previous","value","delta","percent"):
                    self.assertEqual(e[field],target[field])

    def test_tampered_analysis(self):
        self.report["entities"][0]["metrics"]["views"]["delta"]=99999
        with self.assertRaisesRegex(ValueError,"does not match"):
            generate(self.doc,self.report,"pulse")

    def test_missing_cohort(self):
        d=copy.deepcopy(self.doc)
        d["observations"]=[r for r in d["observations"] if r["id"]!="fiction-channel-0-0" and r.get("channel_id")!="fiction-channel-0-0"]
        self.assertEqual(generate(d,analyze(d,AS_OF),"pulse")["status"],"skip")

    def test_missing_latest(self):
        d=copy.deepcopy(self.doc)
        d["observations"]=[r for r in d["observations"] if not (r["id"]=="fiction-channel-2-0" and r["observed_at"]==AS_OF)]
        self.assertEqual(generate(d,analyze(d,AS_OF),"atlas")["status"],"skip")

    def test_no_material_change(self):
        d=copy.deepcopy(self.doc)
        for r in d["observations"]:
            r["counts"]["views"]=10000
        for s in SERIES:
            manifest=generate(d,analyze(d,AS_OF),s)
            self.assertEqual(manifest["status"],"skip")
            self.assertEqual(manifest["segments"],[])
            self.assertEqual(manifest["evidence"],[])

    def test_stale_skip(self):
        for s in SERIES:
            self.assertEqual(generate(self.doc,analyze(self.doc,"2026-01-06T00:00:00Z"),s)["status"],"skip")

    def test_breakout_dual_threshold(self):
        d=copy.deepcopy(self.doc)
        for r in d["observations"]:
            if r["kind"]=="video":
                r["counts"]["views"]=1 if r["observed_at"]!=AS_OF else 3
        self.assertEqual(generate(d,analyze(d,AS_OF),"breakout")["status"],"skip")

    def test_no_live(self):
        self.doc["mode"]="live"
        with self.assertRaises(ValueError):
            generate(self.doc,self.report,"pulse")

if __name__=="__main__":
    unittest.main()
