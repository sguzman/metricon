"""Animate generated pixel sprites and the existing light pixels in scene plates."""
from functools import lru_cache
import math

import numpy as np
from PIL import Image, ImageDraw
from art_assets import image_asset


@lru_cache(maxsize=48)
def ambient_sprite(name, width, height, opacity=255):
    im = image_asset(f"ambient/{name}.png").resize((width, height), Image.Resampling.NEAREST)
    if opacity != 255:
        im.putalpha(im.getchannel("A").point(lambda a: a * opacity // 255))
    return im


@lru_cache(maxsize=3)
def sky_mask(kind):
    # The skyline masks keep moving sky sprites behind the buildings.
    outlines = {
        "night": [(0, 50), (65, 44), (80, 25), (110, 38), (145, 27),
                  (180, 49), (208, 36), (235, 13), (252, 0), (270, 38),
                  (300, 29), (330, 48), (360, 36), (390, 49), (410, 21),
                  (430, 29), (450, 52), (480, 34), (505, 44), (530, 32),
                  (555, 22), (585, 37), (615, 25), (640, 34)],
        "dusk": [(0, 0), (70, 16), (145, 32), (205, 59), (270, 75),
                 (325, 100), (390, 115), (450, 135), (520, 145), (640, 150)],
        "day": [(0, 0), (110, 0), (170, 27), (230, 58), (290, 92),
                (350, 119), (405, 132), (450, 143), (480, 117),
                (520, 75), (565, 27), (610, 0), (640, 0)],
    }
    mask = Image.new("L", (640, 360))
    line = outlines[kind]
    ImageDraw.Draw(mask).polygon([(0, 0), (640, 0), *reversed(line)], fill=255)
    # Keep the original sun or moon visible.
    lights = {"night": (511, 5, 550, 41), "dusk": (539, 124, 585, 169),
              "day": (438, 6, 478, 53)}
    ImageDraw.Draw(mask).ellipse(lights[kind], fill=0)
    return mask


def sky_motion(scene, t, kind):
    cloud = {"night": "cloud-night", "dusk": "cloud-dusk", "day": "cloud-day"}[kind]
    layer = Image.new("RGBA", scene.size)
    # Different speeds give the clouds depth without moving the scene plate.
    for offset, y, speed, width, height in ((30, 2, 2.2, 90, 25),
                                          (355, 15, 1.3, 68, 19),
                                          (560, 4, 1.7, 76, 21)):
        x = round((offset + t * speed) % (640 + width)) - width
        layer.paste(ambient_sprite(cloud, width, height, 190), (x, y))
    # Two hand-painted wing poses alternate during each flight.
    for offset, y, speed, size in ((125, 28, 11, 17), (410, 43, 8, 13),
                                    (630, 20, 10, 15)):
        x = round((offset - t * speed) % 690) - 25
        wing = "gull-up" if int(t * 4 + offset) % 2 else "gull-down"
        bob = round(2 * math.sin(t * 1.7 + offset))
        layer.paste(ambient_sprite(wing, size, round(size * .75)), (x, y + bob))
    layer.putalpha(Image.fromarray(np.minimum(np.asarray(layer.getchannel("A")),
                                             np.asarray(sky_mask(kind)))))
    scene.alpha_composite(layer)


@lru_cache(maxsize=1)
def night_windows():
    base = np.asarray(image_asset("scenes/city-night.png"))
    rgb = base[:, :, :3].astype(np.int16)
    yy, xx = np.indices(base.shape[:2])
    # Select warm illuminated pixels within individual building facades.
    zones = ((0, 120, 74, 212), (78, 150, 156, 232), (165, 163, 268, 235),
             (275, 145, 340, 228), (355, 150, 445, 230), (485, 140, 561, 227),
             (567, 120, 640, 228))
    warm = (rgb[:, :, 0] > 115) & (rgb[:, :, 0] > rgb[:, :, 1] + 12) & (rgb[:, :, 1] > rgb[:, :, 2] + 9)
    masks = []
    for x0, y0, x1, y1 in zones:
        masks.append(warm & (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1))
    return base, masks


def window_lights(scene, t):
    base, masks = night_windows()
    pixels = np.array(scene)
    for i, mask in enumerate(masks):
        # Slow, independent changes in brightness resemble rooms switching on.
        wave = (1 + math.sin(t * (.8 + i * .09) + i * 2.3)) / 2
        dip = max(0, (wave - .78) / .22) * .32
        pixels[mask, :3] = np.clip(base[mask, :3].astype(float) * (1 - dip), 0, 255)
    return Image.fromarray(pixels)
