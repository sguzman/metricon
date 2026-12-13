import unittest
from metricon import fixture, analyze
from editorial import generate
from city import City
from living import data_for, Renderer, state, BEATS

class LivingTests(unittest.TestCase):
    def setUp(self):
        self.doc=fixture();self.report=analyze(self.doc,"2026-01-04T00:00:00Z")
        self.manifest=generate(self.doc,self.report,"pulse")
        self.data=data_for(self.doc,self.report,self.manifest)
    def test_exact_evidence(self):
        self.assertEqual([r["value"] for r in self.data["rows"]],[960,560,160])
        self.assertEqual(self.data["gap"],800)
        self.assertEqual(len(self.data["evidence_ids"]),9)
    def test_tamper(self):
        self.manifest["evidence"][0]["delta"]+=1
        with self.assertRaises(ValueError):data_for(self.doc,self.report,self.manifest)
    def test_world_deterministic(self):
        c=City()
        self.assertEqual(c.draw(2).tobytes(),City().draw(2).tobytes())
        self.assertNotEqual(c.draw(2).tobytes(),c.draw(2.5).tobytes())
    def test_hud_reveal(self):
        self.assertEqual(state(8)["opacity"],0)
        self.assertEqual(state(12)["bars"],[1,1,1])
        self.assertEqual(state(16)["opacity"],1)
    def test_continuous_hold_motion(self):
        r=Renderer(self.data)
        for a,b,_ in BEATS:
            t=(a+b)/2
            x=r.frame(t);y=r.frame(t+.5)
            self.assertEqual(x.size,(1280,720))
            self.assertNotEqual(x.crop((800,155,1280,640)).tobytes(),y.crop((800,155,1280,640)).tobytes())
            self.assertEqual(x.tobytes(),r.frame(t).tobytes())
if __name__=="__main__":unittest.main()
