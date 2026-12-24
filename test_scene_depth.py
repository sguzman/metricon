import unittest
from unittest.mock import patch

from environments import Coast, Morning


class SceneDepthTests(unittest.TestCase):
    def test_tram_approaches_on_centerline(self):
        with patch("environments.place") as place:
            Morning().draw(5)
            first = place.call_args_list[0].args
            place.reset_mock()
            Morning().draw(45)
            last = place.call_args_list[0].args
        self.assertEqual(first[1], "tram-front")
        self.assertEqual(last[1], "tram-front")
        self.assertGreater(last[3][0], first[3][0])
        self.assertLessEqual(abs(last[2][0] + last[3][0] / 2 - 320), 1)
        self.assertGreater(last[2][1] + last[3][1], first[2][1] + first[3][1])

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
