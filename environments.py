"""Coastal and morning scenes composed only from generated pixel-art assets."""
from PIL import Image
from art_assets import image_asset, place
from ambient import sky_motion

W, H = 640, 360


class Coast:
    def draw(self, t: float) -> Image.Image:
        scene = image_asset("scenes/coast-dusk.png").copy()
        sky_motion(scene, t, "dusk")

        ferry_w, ferry_h = 112, 64
        ferry_x = round((90 + t * 8) % (W + ferry_w)) - ferry_w
        place(scene, "ferry", (ferry_x, 246), (ferry_w, ferry_h))

        sail_w, sail_h = 58, 73
        sail_x = round((335 - t * 4.6) % (W + sail_w)) - sail_w
        place(scene, "sailboat", (sail_x, 242), (sail_w, sail_h))

        cargo_w, cargo_h = 100, 44
        cargo_x = round((410 + t * 6.2) % (W + cargo_w)) - cargo_w
        place(scene, "cargo-launch", (cargo_x, 278), (cargo_w, cargo_h))

        return scene


class Morning:
    def draw(self, t: float) -> Image.Image:
        scene = image_asset("scenes/town-morning.png").copy()
        sky_motion(scene, t, "day")

        tram_w, tram_h = 104, 44
        # The tram approaches from the vanishing point, growing along the rails.
        travel = (t / 28 + .32) % 1
        tram_scale = .22 + .95 * travel
        tram_size = (round(tram_w * tram_scale), round(tram_h * tram_scale))
        wheel_x = round(450 - 560 * travel)
        wheel_y = round(145 + 218 * travel)
        place(scene, "tram", (wheel_x - tram_size[0] // 2, wheel_y-tram_size[1]), tram_size)

        riders = (("cyclist-casual", 3.0, 0), ("cyclist-gardener", 3.6, 105),
                  ("cyclist-delivery", 3.2, 210))
        for name, speed, offset in riders:
            width, height = 44, 48
            x = 350 + round((offset + t * speed) % (300 + width)) - width
            y = 286 - round(max(0, x - 350) * .035)
            place(scene, name, (x, y), (width, height))

        pedestrian_w, pedestrian_h = 25, 43
        pedestrian_x = 485 + round((30 + t * 2.2) % (190 + pedestrian_w)) - pedestrian_w
        place(scene, "pedestrian", (pedestrian_x, 297), (pedestrian_w, pedestrian_h))

        return scene
