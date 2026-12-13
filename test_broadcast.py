import copy
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from metricon import fixture, analyze
from editorial import generate, SERIES
from broadcast import build, write_storyboard

NS={"s":"http://www.w3.org/2000/svg"}
class BroadcastTests(unittest.TestCase):
    def setUp(self):
        self.doc=fixture()
        self.report=analyze(self.doc,"2026-01-04T00:00:00Z")
    def test_all_frames(self):
        for series in SERIES:
            m=generate(self.doc,self.report,series)
            frames=build(self.doc,self.report,m)
            self.assertEqual(len(frames),3)
            self.assertEqual(frames,build(self.doc,self.report,m))
            for svg in frames:
                root=ET.fromstring(svg)
                self.assertEqual(root.attrib["viewBox"],"0 0 1280 720")
                self.assertIsNotNone(root.find("s:title",NS))
                self.assertIsNotNone(root.find("s:desc",NS))
                self.assertIn("FICTIONAL DEMO",svg)
                self.assertNotIn("<script",svg)
                self.assertIn("2026-01-04 00:00:00 UTC",svg)
    def test_numeric_evidence(self):
        for series,values in (("pulse",("960","560","160")),("breakout",("920","1,130","22.8%")),("atlas",("900","960","1,020"))):
            svg=build(self.doc,self.report,generate(self.doc,self.report,series))[1]
            for v in values: self.assertIn(v,svg)
    def test_tamper(self):
        m=generate(self.doc,self.report,"pulse")
        m["evidence"][0]["delta"]=999999
        with self.assertRaises(ValueError): build(self.doc,self.report,m)
    def test_skip(self):
        r=analyze(self.doc,"2026-01-06T00:00:00Z")
        with self.assertRaises(ValueError): build(self.doc,r,generate(self.doc,r,"pulse"))
    def test_local_preview(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)
            write_storyboard(out,self.doc,self.report,generate(self.doc,self.report,"atlas"))
            self.assertEqual({p.name for p in out.iterdir()},{"01.svg","02.svg","03.svg","index.html"})
            self.assertIn("prefers-reduced-motion", (out/"index.html").read_text())
            self.assertNotIn("https://",(out/"index.html").read_text())
