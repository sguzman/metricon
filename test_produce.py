import unittest
from produce import caption_cues,srt_time,srt_document,scene_for

class ProductionTests(unittest.TestCase):
    def test_srt_clock(self):
        self.assertEqual(srt_time(0),"00:00:00,000")
        self.assertEqual(srt_time(61.234),"00:01:01,234")
        self.assertEqual(srt_time(3661.999),"01:01:01,999")
    def test_caption_coverage(self):
        cues=caption_cues("one two three four five six seven eight nine ten",4.0,4)
        self.assertEqual(len(cues),3)
        self.assertEqual(cues[0][0],0)
        self.assertAlmostEqual(cues[-1][1],4.0)
        self.assertEqual(" ".join(" ".join(cue[2].replace("\n"," ").split()) for cue in cues).split(),"one two three four five six seven eight nine ten")
    def test_caption_monotonic(self):
        cues=caption_cues(" ".join(f"word{i}" for i in range(33)),8.5)
        self.assertTrue(all(a[0]<a[1] for a in cues))
        self.assertTrue(all(cues[i][1]<=cues[i+1][0]+0.001 for i in range(len(cues)-1)))
    def test_scene_map(self):
        self.assertEqual(scene_for("lead"),0)
        self.assertEqual(scene_for("disclosure"),0)
        self.assertEqual(scene_for("limitations"),2)
        self.assertEqual(scene_for("story"),1)
    def test_srt_document(self):
        value=srt_document([(0,1.25,"first line\nsecond line"),(1.25,2.5,"next")])
        self.assertIn("00:00:01,250 --> 00:00:02,500",value)
        self.assertIn("first line\nsecond line",value)

if __name__=="__main__": unittest.main()
