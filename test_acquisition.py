import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from acquisition import Store, Denied, BudgetExceeded, check_config, normalize_counts, audit_event, batches

CONFIG=json.loads((Path(__file__).parent/"config/pilot.json").read_text())
D1="2026-01-01T00:00:00Z"
D2="2026-01-02T00:00:00Z"
D8="2026-01-08T00:00:00Z"


class AcquisitionTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)/"mock.sqlite"
        self.config=copy.deepcopy(CONFIG)

    def open(self):
        return Store(self.path,self.config)

    def test_all_real_capabilities_denied(self):
        for key in CONFIG["capabilities"]:
            c=copy.deepcopy(CONFIG);c["capabilities"][key]=True
            with self.assertRaises(Denied): Store(self.path,c)
        self.assertFalse(self.path.exists())

    def test_missing_capability_and_limit_denied(self):
        c=copy.deepcopy(CONFIG);del c["capabilities"]["upload"]
        with self.assertRaises(Denied):check_config(c)
        c=copy.deepcopy(CONFIG);c["limits"]["channels"]=61
        with self.assertRaises(Denied):check_config(c)
        c=copy.deepcopy(CONFIG);c["mode"]="live"
        with self.assertRaises(Denied):check_config(c)

    def test_missing_is_null_not_zero(self):
        self.assertEqual(normalize_counts("channel",{"views":12,"videos":0}),
                         {"views":12,"subscribers":None,"videos":0})
        for bad in (True,-1,"12",1.5):
            with self.assertRaises(ValueError): normalize_counts("video",{"views":bad})
        with self.open() as s:
            s.capture(D1,D1)
            rows=s.read(D1)["observations"]
            self.assertEqual(len(rows),18)
            self.assertEqual(sum(r["counts"].get("subscribers",1) is None for r in rows),3)

    def test_retention_boundary_and_restart(self):
        with self.open() as s:
            s.capture(D1,D1);s.capture(D2,D2)
        with self.open() as s:
            self.assertEqual(len(s.read("2026-01-07T23:59:59Z")["observations"]),36)
            self.assertEqual(s.purge(D8),18)
            rows=s.read(D8)["observations"]
            self.assertEqual(len(rows),18)
            self.assertTrue(all(r["observed_at"]==D2 for r in rows))
            self.assertEqual(s.purge("2026-01-09T00:00:00Z"),18)
            self.assertEqual(s.read("2026-01-09T00:00:00Z")["observations"],[])

    def test_read_also_enforces_expiry(self):
        with self.open() as s:
            s.capture(D1,D1)
            self.assertEqual(s.read(D8)["observations"],[])

    def test_cascade_delete(self):
        with self.open() as s:
            s.capture(D1,D1);s.capture(D2,D2)
            self.assertEqual(s.delete_entity("fiction-channel-0-0",D2),4)
            rows=s.read(D2)["observations"]
            self.assertEqual(len(rows),32)
            self.assertFalse(any(r["id"]=="fiction-channel-0-0" or r.get("channel_id")=="fiction-channel-0-0" for r in rows))
        with self.open() as s:self.assertEqual(len(s.read(D2)["observations"]),32)

    def test_duplicate_capture_not_duplicate_storage(self):
        with self.open() as s:
            s.capture(D1,D1);s.capture(D1,D1)
            self.assertEqual(len(s.read(D1)["observations"]),18)
            self.assertEqual(s.usage(D1),{"other":4})

    def test_budget_persists_and_resets(self):
        self.config["limits"]["other_quota_units_per_day"]=3
        with self.open() as s:
            s.capture(D1,D1)
            self.assertEqual(s.reserve("videos.list",1,D1),3)
        with self.open() as s:
            with self.assertRaises(BudgetExceeded):s.capture(D1,D1)
            self.assertEqual(s.usage(D1),{"other":3})
            s.capture(D2,D2)
            self.assertEqual(s.usage(D2),{"other":2})

    def test_search_separate_and_unknown_endpoint(self):
        self.config["limits"]["search_requests_per_day"]=1
        with self.open() as s:
            s.reserve("search.list",1,D1)
            with self.assertRaises(BudgetExceeded):s.reserve("search.list",1,D1)
            with self.assertRaises(Denied):s.reserve("videos.insert",1,D1)
            s.capture(D1,D1)
            self.assertEqual(s.usage(D1),{"other":2,"search":1})

    def test_no_future_expired_or_clock_rollback(self):
        with self.open() as s:
            with self.assertRaises(Denied):s.capture(D2,D1)
            with self.assertRaises(Denied):s.capture(D1,D8)
            s.capture(D2,D2)
            with self.assertRaises(Denied):s.read(D1)

    def test_entity_limit_before_budget(self):
        self.config["limits"]["channels"]=8
        with self.open() as s:
            with self.assertRaises(Denied):s.capture(D1,D1)
            self.assertEqual(s.usage(D1),{})

    def test_batch_plan(self):
        self.assertEqual([batches(n) for n in (0,1,50,51,300)],[0,1,1,2,6])

    def test_redacted_error_and_audit(self):
        secret="FAKE-KEY-DO-NOT-LOG"
        with self.assertRaises(ValueError):audit_event(secret)
        bad=Path(self.tmp.name)/"bad.json"
        bad.write_text(json.dumps({"mode":secret}))
        p=subprocess.run([sys.executable,str(Path(__file__).parent/"acquisition.py"),str(self.path),
                          "--config",str(bad),"--now",D1,"inspect"],capture_output=True,text=True)
        self.assertEqual(p.returncode,2)
        self.assertNotIn(secret,p.stdout+p.stderr)
        self.assertEqual(json.loads(p.stdout)["action"],"error")
        self.assertFalse(self.path.exists())

    def test_secret_like_entity_not_saved(self):
        with self.open() as s:
            s.capture(D1,D1)
            with self.assertRaises(Denied):s.delete_entity("FAKE-KEY-DO-NOT-LOG",D1)
        self.assertNotIn(b"FAKE-KEY-DO-NOT-LOG",self.path.read_bytes())


if __name__=="__main__":
    unittest.main()
