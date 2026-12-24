import unittest
from unittest.mock import patch

from environments import Coast, Morning


class SceneDepthTests(unittest.TestCase):
    def test_juniper_uses_square_and_no_tram(self):
        with patch("environments.place") as place:
            Morning().draw(20)
        self.assertTrue(all(call.args[1] != "tram-front" for call in place.call_args_list))
        self.assertGreater(len(place.call_args_list), 0)

    def test_walkers_follow_ground_plane_scale(self):
        from environments import walker_size, BENCH_PIXEL_HEIGHT, BENCH_FOOT_Y
        self.assertGreater(walker_size(BENCH_FOOT_Y)[1], 1.8 * BENCH_PIXEL_HEIGHT)
        self.assertLess(walker_size(266)[1], walker_size(276)[1])
        self.assertLess(walker_size(276)[1], walker_size(286)[1])
        with patch("environments.place") as place:
            for t in (0, 10, 22, 35, 51):
                Morning().draw(t)
        for call in place.call_args_list:
            _, name, (x, y), (width, height) = call.args
            self.assertTrue(name.startswith(("walk-left-", "walk-right-")))
            self.assertIn(y + height, (266, 276, 286))
            self.assertEqual((width, height), walker_size(y + height))

    def test_walk_cycle_changes_pose_on_fixed_ground(self):
        with patch("environments.place") as place:
            Morning().draw(10)
            first = place.call_args_list[0].args
            place.reset_mock()
            Morning().draw(10.26)
            second = place.call_args_list[0].args
        self.assertNotEqual(first[1], second[1])
        self.assertEqual(first[2][1], second[2][1])

    def test_scenes_are_deterministic_and_animated(self):
        for scene in (Coast(), Morning()):
            self.assertEqual(scene.draw(12).tobytes(), scene.draw(12).tobytes())
            self.assertNotEqual(scene.draw(12).tobytes(), scene.draw(12.5).tobytes())

    def test_clouds_move_without_changing_ground_or_lights(self):
        from ambient import drift_painted_sky
        from art_assets import image_asset
        for kind, plate, light in (("dusk", "coast-dusk.png", (580, 150)),
                                   ("night", "city-night.png", (530, 23))):
            original = image_asset("scenes/" + plate).copy()
            moved = original.copy()
            drift_painted_sky(moved, 40, kind)
            self.assertNotEqual(original.tobytes(), moved.tobytes())
            self.assertEqual(original.getpixel(light), moved.getpixel(light))
            self.assertEqual(original.crop((0, 190, 640, 360)).tobytes(),
                             moved.crop((0, 190, 640, 360)).tobytes())

    def test_boats_keep_fixed_waterlines(self):
        with patch("environments.place") as place:
            Coast().draw(10)
            first = [call.args for call in place.call_args_list]
            place.reset_mock()
            Coast().draw(20)
            later = [call.args for call in place.call_args_list]
        for a, b in zip(first, later):
            self.assertEqual(a[1], b[1])
            self.assertEqual(a[2][1], b[2][1])
            self.assertEqual(a[3], b[3])
            self.assertGreater(b[2][0], a[2][0])


if __name__ == "__main__":
    unittest.main()

