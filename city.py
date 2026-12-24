"""Animated city built from generated pixel-art scene and sprite assets."""
from functools import lru_cache
import math
from PIL import Image, ImageDraw
from art_assets import image_asset, place
from ambient import sky_motion, window_lights
from traffic import place_rolling_car, place_bicycle

W, H = 640, 360


@lru_cache(maxsize=1)
def train_foreground_mask():
    """Restore the near buildings and the viaduct parapet over the train."""
    mask = Image.new("L", (W, H))
    draw = ImageDraw.Draw(mask)
    # Trace the separate rooftop silhouettes so the background between them
    # stays visible when the train passes. Coordinates refer to the scene plate.
    draw.polygon([(0, 95), (12, 95), (12, 80), (41, 80), (50, 84),
                  (50, 102), (78, 105), (91, 107), (103, 104),
                  (103, 152), (0, 152)], fill=255)
    draw.polygon([(63, 95), (74, 95), (75, 103), (63, 103)], fill=255)
    draw.polygon([(103, 124), (108, 124), (108, 120), (119, 120),
                  (119, 126), (130, 126), (130, 152), (103, 152)], fill=255)
    draw.polygon([(558, 116), (576, 110), (624, 110), (624, 120),
                  (639, 120), (639, 152), (558, 152)], fill=255)
    draw.rectangle((0, 135, 639, 152), fill=255)
    draw.rectangle((128, 125, 555, 127), fill=255)
    for x in (135, 159, 182, 205, 228, 251, 274, 296, 319, 342,
              365, 388, 410, 433, 456, 479, 502, 525, 548):
        draw.rectangle((x, 127, x + 2, 135), fill=255)
    return mask


class City:
    def draw(self, t: float) -> Image.Image:
        scene = image_asset("scenes/city-night.png").copy()
        sky_motion(scene, t, "night")
        scene = window_lights(scene, t)

        # Generated metro sprite follows the elevated rail in the scene plate.
        train_w, train_h = 190, 48
        train_x = round((640 - (t * 15) % (W + train_w)))
        # The train runs behind the near parapet and foreground buildings.
        foreground = scene.copy()
        place(scene, "metro-long", (train_x, 139-train_h), (train_w, train_h))
        scene = Image.composite(foreground, scene, train_foreground_mask())

        # Cyclists occupy the far lane, behind the nearer cars.
        for name, speed, offset in (("bicycle-teal", 8, 140), ("bicycle-rust", 9.5, 510)):
            x = W - round((offset + t * speed) % (W + 28))
            y = 240 + round(.5 * math.sin(t * 5 + offset))
            place_bicycle(scene, name, (x, y))

        # Generated car sprites cross the wet street at different intervals.
        traffic = (("car-blue", 12, 8), ("car-red-night", 17, 190),
                   ("car-gold-night", 10, 355), ("car-teal-night", 14, 490))
        for name, speed, offset in traffic:
            width, height = 54, 31
            # All four car sprites face left.
            x = W - round((offset + t * speed) % (W + width))
            place_rolling_car(scene, name, (x, 247), (width, height), t, speed, offset)
        return scene
