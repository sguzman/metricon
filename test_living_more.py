import unittest
import numpy as np
from metricon import fixture,analyze
from editorial import generate
from environments import Coast,Morning
from living_more import Renderer,data_for,state,FORMATS

class ExpandedLivingTests(unittest.TestCase):
    def setUp(self):
        self.doc=fixture();self.report=analyze(self.doc,"2026-01-04T00:00:00Z")
    def manifest(self,series):return generate(self.doc,self.report,series)
    def test_breakout_values(self):
        d=data_for(self.doc,self.report,self.manifest("breakout"))
        self.assertEqual((d["previous"],d["current"],d["delta"]),(920,1130,210))
        self.assertAlmostEqual(d["percent"],210/920*100)
    def test_atlas_values(self):
        d=data_for(self.doc,self.report,self.manifest("atlas"))
        self.assertEqual([r["value"] for r in d["rows"]],[900,960,1020])
        self.assertEqual(d["spread"],120)
    def test_tampering_and_skip(self):
        for s in FORMATS:
            m=self.manifest(s);m["evidence"][0]["delta"]+=1
            with self.assertRaises(ValueError):data_for(self.doc,self.report,m)
            report=analyze(self.doc,"2026-01-06T00:00:00Z")
            with self.assertRaises(ValueError):data_for(self.doc,report,generate(self.doc,report,s))
    def test_distinct_worlds(self):
        self.assertNotEqual(Coast().draw(4).tobytes(),Morning().draw(4).tobytes())
        for cls in (Coast,Morning):
            self.assertEqual(cls().draw(4).tobytes(),cls().draw(4).tobytes())
            self.assertNotEqual(cls().draw(4).tobytes(),cls().draw(4.5).tobytes())
    def test_motion_holds_and_hud(self):
        for series,s in FORMATS.items():
            r=Renderer(data_for(self.doc,self.report,self.manifest(series)))
            self.assertEqual(state(series,s["beats"][1][0])["opacity"],0)
            self.assertEqual(state(series,s["beats"][1][0]+4)["bars"],[1,1,1])
            for a,b,_ in s["beats"]:
                t=(a+b)/2
                frame=r.frame(t)
                self.assertEqual(frame.size,(1280,720))
                x=np.array(frame.crop(r.motion_crop()),dtype=np.int16)
                y=np.array(r.frame(t+.5).crop(r.motion_crop()),dtype=np.int16)
                self.assertGreater(float(np.mean(np.max(np.abs(x-y),axis=2)>8)),.005, f'{series} hold {a}-{b} at {t}s')
                self.assertEqual(frame.tobytes(),r.frame(t).tobytes())
if __name__=="__main__":unittest.main()
