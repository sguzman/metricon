import unittest
import numpy as np
import xml.etree.ElementTree as ET
from metricon import fixture, analyze
from editorial import generate, SERIES
from visual_story import build, reading_time
from soundscape import soundtrack, STYLES, RATE

class MusicFirstTests(unittest.TestCase):
    def setUp(self):
        self.doc=fixture();self.report=analyze(self.doc,"2026-01-04T00:00:00Z")
    def test_visual_stories(self):
        for series in SERIES:
            m=generate(self.doc,self.report,series)
            cards=build(self.doc,self.report,m)
            self.assertEqual(len(cards),4)
            self.assertEqual(cards,build(self.doc,self.report,m))
            self.assertEqual({x for c in cards for x in c["evidence_ids"]},{e["id"] for e in m["evidence"]})
            for c in cards:
                ET.fromstring(c["svg"])
                self.assertIn("FICTIONAL DEMO",c["svg"])
                self.assertTrue(8<=c["seconds"]<=20)
            self.assertIn("not unique viewers",cards[-1]["svg"])
    def test_values(self):
        for series,values in (("pulse",("960","560","160","800")),("breakout",("920","1,130","22.8%","210")),("atlas",("900","960","1,020","120"))):
            svg="".join(c["svg"] for c in build(self.doc,self.report,generate(self.doc,self.report,series)))
            for value in values: self.assertIn(value,svg)
    def test_reject_tampering(self):
        m=generate(self.doc,self.report,"pulse");m["evidence"][0]["delta"]=99999
        with self.assertRaises(ValueError): build(self.doc,self.report,m)
    def test_reading_time(self):
        self.assertEqual(reading_time("short"),8)
        self.assertGreater(reading_time("word "*30),reading_time("short"))
    def test_audio(self):
        for style in STYLES:
            a=soundtrack(style,3)
            self.assertEqual(a.shape,(3*RATE,2))
            self.assertTrue(np.isfinite(a).all())
            self.assertLessEqual(np.max(np.abs(a)),.67)
            self.assertGreater(np.sqrt(np.mean(a*a)),.025)
            self.assertTrue(np.allclose(a[0],0) and np.allclose(a[-1],0))
    def test_deterministic_music(self):
        self.assertTrue(np.array_equal(soundtrack("morning",2),soundtrack("morning",2)))
        self.assertFalse(np.array_equal(soundtrack("morning",2),soundtrack("coastal",2)))

if __name__=="__main__": unittest.main()
