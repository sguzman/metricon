"""Rotate the painted wheel pixels while keeping each car body fixed."""
from functools import lru_cache
import math

from PIL import Image, ImageDraw, ImageEnhance
from art_assets import image_asset

WHEEL_CENTERS = ((29, 58), (108, 58))
WHEEL_RADIUS = 11
PHASES = 48


@lru_cache(maxsize=1)
def wheel_mask():
    size = WHEEL_RADIUS * 2 + 1
    mask = Image.new("L", (size, size))
    ImageDraw.Draw(mask).ellipse((0, 0, size - 1, size - 1), fill=255)
    return mask


@lru_cache(maxsize=256)
def rolling_car(name, width, height, phase):
    car = image_asset(f"sprites/{name}.png").copy()
    angle = phase * 360 / PHASES
    radius = WHEEL_RADIUS
    for cx, cy in WHEEL_CENTERS:
        box = (cx - radius, cy - radius, cx + radius + 1, cy + radius + 1)
        wheel = car.crop(box).rotate(angle, resample=Image.Resampling.NEAREST,
                                     center=(radius, radius))
        car.paste(wheel, box[:2], wheel_mask())
    return car.resize((width, height), Image.Resampling.NEAREST)


def place_rolling_car(scene, name, xy, size, t, speed, offset):
    # Cars move left. Positive Pillow rotation rolls their wheels counterclockwise.
    radius = WHEEL_RADIUS * size[0] / 132
    turns = (t * speed + offset) / (2 * math.pi * radius)
    phase = round(turns * PHASES) % PHASES
    car = rolling_car(name, *size, phase)
    scene.paste(car, xy, car)


@lru_cache(maxsize=4)
def bicycle_sprite(name, size):
    # Filter the fine spokes at delivery size, then keep a crisp alpha edge.
    bike = image_asset(f"sprites/{name}.png").resize(size, Image.Resampling.LANCZOS)
    bike = ImageEnhance.Brightness(bike).enhance(1.3)
    bike.putalpha(bike.getchannel("A").point(lambda a: 255 if a >= 105 else 0))
    return bike


def place_bicycle(scene, name, xy):
    bike = bicycle_sprite(name, (31, 33))
    scene.paste(bike, xy, bike)
