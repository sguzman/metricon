import copy
import unittest

from scene_language import KINDS, load_scene, validate_scene


class SceneLanguageTests(unittest.TestCase):
    def test_all_scene_plans_validate(self):
        for kind in KINDS:
            spec = load_scene(kind)
            validate_scene(spec, kind)
            self.assertTrue(spec["objects"])

    def test_rejects_diagonal_motion(self):
        spec = copy.deepcopy(load_scene("dusk"))
        spec["layers"][0]["axis"] = "diagonal"
        with self.assertRaises(ValueError):
            validate_scene(spec, "dusk")

    def test_rejects_birds_behind_sky(self):
        spec = copy.deepcopy(load_scene("night"))
        spec["layers"].reverse()
        with self.assertRaises(ValueError):
            validate_scene(spec, "night")

    def test_rejects_mismatched_plate(self):
        spec = copy.deepcopy(load_scene("plaza"))
        spec["plate"] = "city-night.png"
        with self.assertRaises(ValueError):
            validate_scene(spec, "plaza")

    def test_rejects_invalid_depth_and_nonfinite_motion(self):
        spec = copy.deepcopy(load_scene("night"))
        spec["objects"].reverse()
        with self.assertRaises(ValueError):
            validate_scene(spec, "night")
        spec = copy.deepcopy(load_scene("dusk"))
        spec["objects"][0]["speed"] = float("nan")
        with self.assertRaises(ValueError):
            validate_scene(spec, "dusk")


if __name__ == "__main__":
    unittest.main()
