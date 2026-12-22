import json
from pathlib import Path
import tempfile
import unittest
from acquisition import Store, BudgetExceeded


class PlaylistQuotaTests(unittest.TestCase):
    def test_playlist_uses_other_bucket(self):
        config=json.loads((Path(__file__).parent/"config/pilot.json").read_text())
        with tempfile.TemporaryDirectory() as tmp:
            with Store(Path(tmp)/"mock.sqlite",config) as store:
                now="2026-01-01T00:00:00Z"
                self.assertEqual(store.reserve("playlistItems.list",2,now),2)
                self.assertEqual(store.reserve("search.list",1,now),1)
                self.assertEqual(store.usage(now),{"other":2,"search":1})
                with self.assertRaises(BudgetExceeded):
                    store.reserve("playlistItems.list",1001,now)


if __name__ == "__main__":
    unittest.main()
