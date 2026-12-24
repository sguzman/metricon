import unittest
from unittest.mock import patch

from environments import Coast, Morning


class SceneDepthTests(unittest.TestCase):
    def test_juniper_uses_square_and_no_tram(self):
        with patch("environments.place") as place:
            Morning().draw(20)
        self.assertTrue(all(call.args[1] != "tram-front" for call in place.call_args_list))
        self.assertGreater(len(place.call_args_list), 0)

    def test_walkers_stay_on_paved_ground(self):
        with patch("environments.place") as place:
            for t in (0, 10, 22, 35, 51):
                Morning().draw(t)
        for call in place.call_args_list:
            _, name, (x, y), (width, height) = call.args
            self.assertTrue(name.startswith(("walk-left-", "walk-right-")))
            self.assertIn(y + height, (276, 286, 296))
            self.assertEqual(height, 40)
            self.assertGreaterEqual(x, 85)
            self.assertLessEqual(x + width, 570)

    def test_walk_cycle_changes_pose_on_fixed_ground(self):
        with patch("environments.place") as place:
            Morning().draw(10)
            first = place.call_args_list[0].args
            place.reset_mock()
            Morning().draw(10.34)
            second = place.call_args_list[0].args
        self.assertNotEqual(first[1], second[1])
        self.assertEqual(first[2][1], second[2][1])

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

