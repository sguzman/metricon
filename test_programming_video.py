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

    def test_level_up_has_a_brief_celebration(self):
        renderer = Renderer()
        opening = renderer.frame(17.5)
        burst = renderer.frame(19.5)
        settled = renderer.frame(21.5)
        self.assertNotEqual(opening.tobytes(), burst.tobytes())
        self.assertNotEqual(burst.tobytes(), settled.tobytes())


if __name__ == "__main__":
    unittest.main()
