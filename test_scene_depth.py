import unittest
from unittest.mock import patch

from environments import Coast, Morning


class SceneDepthTests(unittest.TestCase):
    def test_tram_recedes_along_track(self):
        from environments import angled_tram
        near, h_near, rise_near = angled_tram(240)
        far, h_far, rise_far = angled_tram(100)
        self.assertGreater(near.width, far.width)
        self.assertGreater(h_near, h_far)
        self.assertAlmostEqual(rise_near / near.width, .18, places=2)
        self.assertAlmostEqual(rise_far / far.width, .18, places=2)
        self.assertNotEqual(Morning().draw(15).tobytes(), Morning().draw(35).tobytes())

    def test_scenes_are_deterministic_and_animated(self):
        for scene in (Coast(), Morning()):
            self.assertEqual(scene.draw(12).tobytes(), scene.draw(12).tobytes())
            self.assertNotEqual(scene.draw(12).tobytes(), scene.draw(12.5).tobytes())

    def test_boats_approach(self):
        with patch("environments.place") as place:
            Coast().draw(2)
            first = place.call_args_list[0].args
            place.reset_mock()
            Coast().draw(20)
            last = place.call_args_list[0].args
        self.assertEqual(first[1], "bay-ferry")
        self.assertGreater(last[3][1], first[3][1])


if __name__ == "__main__":
    unittest.main()
