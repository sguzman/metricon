import unittest
import copy
import numpy as np
from art_assets import image_asset
from ambient import clear_sky_plate, drift_painted_sky
from scene_language import load_scene, validate_scene


class CloudLayerTests(unittest.TestCase):
    def test_sky_is_fixed_outside_clouds(self):
        for kind, plate in (("night", "city-night.png"), ("dusk", "coast-dusk.png"),
                            ("plaza", "juniper-square.png")):
            a = image_asset("scenes/" + plate).copy()
            b = a.copy()
            drift_painted_sky(a, 0, kind)
            drift_painted_sky(b, 40, kind)
            aa, bb = np.asarray(a), np.asarray(b)
            mask = clear_sky_plate(kind)[1]
            self.assertTrue(np.array_equal(aa[~mask], bb[~mask]))
            self.assertFalse(np.array_equal(aa[mask], bb[mask]))
            # Pixels outside the sky region are unchanged from the plate.
            original = np.asarray(image_asset("scenes/" + plate))
            self.assertTrue(np.array_equal(aa[~mask], original[~mask]))

    def test_clouds_require_horizontal_motion_and_known_sprites(self):
        spec = copy.deepcopy(load_scene("dusk"))
        spec["layers"][1]["axis"] = "diagonal"
        with self.assertRaises(ValueError):
            validate_scene(spec, "dusk")
        spec = copy.deepcopy(load_scene("dusk"))
        spec["layers"][1]["actors"][0]["sprite"] = "missing"
        with self.assertRaises(ValueError):
            validate_scene(spec, "dusk")

    def test_clouds_are_separate_from_sky_and_birds(self):
        for kind in ("night", "dusk", "plaza"):
            spec = load_scene(kind)
            self.assertEqual([x["type"] for x in spec["layers"]],
                             ["clear_sky", "clouds", "birds"])
            self.assertTrue(all(a["speed"] > 0 for a in spec["layers"][1]["actors"]))


if __name__ == "__main__":
    unittest.main()
