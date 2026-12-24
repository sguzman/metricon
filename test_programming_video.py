import unittest
from programming_video import Renderer, evidence, DURATION


class ProgrammingVideoTests(unittest.TestCase):
    def test_evidence(self):
        data = evidence()
        self.assertTrue(data["fictional"])
        self.assertEqual(data["observed"], 20)
        self.assertEqual(len(data["leaders"]), 4)
        self.assertGreater(data["milestone"]["to_level"], data["milestone"]["from_level"])

    def test_frames_and_motion(self):
        renderer = Renderer()
        for t in (3, 12, 22, 29):
            a, b = renderer.frame(t), renderer.frame(t+.5)
            self.assertEqual(a.size, (1280, 720))
            self.assertNotEqual(a.tobytes(), b.tobytes())
        with self.assertRaises(ValueError):
            renderer.frame(DURATION)


if __name__ == "__main__":
    unittest.main()
