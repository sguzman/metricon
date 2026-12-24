"""Coastal and morning scenes composed only from generated pixel-art assets."""
from PIL import Image
from art_assets import image_asset, place

W, H = 640, 360


class Coast:
    def draw(self, t: float) -> Image.Image:
        scene = image_asset("scenes/coast-dusk.png").copy()

        ferry_w, ferry_h = 112, 64
        ferry_x = round((640 - (t * 8) % (W + ferry_w)))
        place(scene, "ferry", (ferry_x, 246), (ferry_w, ferry_h))

        sail_w, sail_h = 58, 73
        sail_x = round((335 - t * 4.6) % (W + sail_w)) - sail_w
        place(scene, "sailboat", (sail_x, 242), (sail_w, sail_h))

        cargo_w, cargo_h = 100, 44
        cargo_x = round((90 + t * 6.2) % (W + cargo_w)) - cargo_w
        place(scene, "cargo-launch", (cargo_x, 278), (cargo_w, cargo_h))

        birds = (("gull-glide", 9, 15), ("gull-rise", 7, 250), ("gull-dive", 11, 445))
        for name, speed, offset in birds:
            width, height = 42, 22
            x = round((offset + t * speed) % (W + width)) - width
            y = 55 + (offset % 3) * 15
            place(scene, name, (x, y), (width, height))
        return scene


class Morning:
    def draw(self, t: float) -> Image.Image:
        scene = image_asset("scenes/town-morning.png").copy()

        tram_w, tram_h = 104, 44
        tram_x = round((t * 7) % 405) - tram_w
        tram_y = 286 - round(max(0, tram_x) * .15)
        tram_scale = .58 + .42 * max(0, min(1, tram_x / 405))
        place(scene, "tram", (tram_x, tram_y),
              (round(tram_w * tram_scale), round(tram_h * tram_scale)))

        riders = (("cyclist-casual", 3.0, 0), ("cyclist-gardener", 3.6, 105),
                  ("cyclist-delivery", 3.2, 210))
        for name, speed, offset in riders:
            width, height = 44, 48
            x = 350 + round((offset + t * speed) % (300 + width)) - width
            y = 286 - round(max(0, x - 350) * .035)
            place(scene, name, (x, y), (width, height))

        pedestrian_w, pedestrian_h = 25, 43
        pedestrian_x = 485 + round((170 - t * 2.2) % (190 + pedestrian_w)) - pedestrian_w
        place(scene, "pedestrian", (pedestrian_x, 297), (pedestrian_w, pedestrian_h))

        for name, speed, offset in (("gull-glide", 8, 90), ("gull-rise", 6, 370)):
            width, height = 39, 21
            x = round((offset + t * speed) % (W + width)) - width
            y = 45 + (offset % 3) * 13
            place(scene, name, (x, y), (width, height))
        return scene
