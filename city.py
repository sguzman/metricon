"""Animated city built from generated pixel-art scene and sprite assets."""
from PIL import Image
from art_assets import image_asset, place

W, H = 640, 360


class City:
    def draw(self, t: float) -> Image.Image:
        scene = image_asset("scenes/city-night.png").copy()

        # Generated metro sprite follows the elevated rail in the scene plate.
        train_w, train_h = 190, 48
        train_x = round((640 - (t * 15) % (W + train_w)))
        place(scene, "metro-long", (train_x, 102), (train_w, train_h))

        # Generated car sprites cross the wet street at different intervals.
        traffic = (("car-blue", 12, 8), ("car-red-night", 17, 190),
                   ("car-gold-night", 10, 355), ("car-teal-night", 14, 490))
        for name, speed, offset in traffic:
            width, height = 54, 31
            x = round((offset + t * speed) % (W + width)) - width
            place(scene, name, (x, 258), (width, height))
        return scene
