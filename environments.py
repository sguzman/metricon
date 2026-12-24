"""Pixel-art waterfront and street scenes with depth-aware movement."""
from functools import lru_cache
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from art_assets import image_asset, place
from ambient import sky_motion

W, H = 640, 360


@lru_cache(maxsize=1)
def water_area():
    # Keep the shoreline, piers and foreground promenade fixed.
    mask = Image.new("L", (W, H))
    ImageDraw.Draw(mask).polygon([(390, 184), (639, 184), (639, 359),
        (405, 359), (350, 331), (305, 300), (250, 269), (204, 242),
        (180, 230), (218, 222), (270, 209), (345, 199)], fill=255)
    mask = mask.filter(ImageFilter.MinFilter(9))
    return np.nonzero(np.asarray(mask))


def water_motion(scene, t):
    """Move the painted reflections in small, depth-dependent ripples."""
    ys, xs = water_area()
    pixels = np.array(scene)
    depth = np.clip((ys - 180) / 180, 0, 1)
    displacement = np.rint((1 + 4 * depth) * np.sin(ys * .34 + xs * .025 - t * 2.1)
                           + depth * np.sin(ys * .73 - t * 1.3)).astype(int)
    source_x = np.clip(xs + displacement, 0, W - 1)
    pixels[ys, xs] = pixels[ys, source_x]
    return Image.fromarray(pixels)


class Coast:
    def draw(self, t: float) -> Image.Image:
        scene = image_asset("scenes/coast-dusk.png").copy()
        sky_motion(scene, t, "dusk")
        scene = water_motion(scene, t)

        # Bow-facing boats travel out of the distance toward the viewer.
        for name, period, phase, far_x, near_x, max_height, ratio in (
            ("bay-ferry", 42, .18, 535, 710, 85, 140/145),
            ("bay-sail", 47, .06, 460, 410, 86, 126/180),
        ):
            u = (t / period + phase) % 1
            depth = u * u
            foot_y = round(190 + 290 * depth)
            x = round(far_x + (near_x - far_x) * depth)
            height = max(3, round(3 + max_height * 1.35 * depth))
            width = max(3, round(height * ratio))
            place(scene, name, (x - width // 2, foot_y - height), (width, height))
        return scene


@lru_cache(maxsize=1)
def plaza_water():
    base = np.asarray(image_asset("scenes/juniper-square.png"))[:, :, :3].astype(np.int16)
    r, g, b = base.transpose(2, 0, 1)
    yy, xx = np.indices((H, W))
    # Restrict motion to the painted water curtains and basin.
    curtains = (((xx > 288) & (xx < 350) & (yy > 171) & (yy < 186)) |
                ((xx > 262) & (xx < 374) & (yy > 190) & (yy < 219)))
    basin = ((xx - 320) / 115) ** 2 + ((yy - 220) / 6) ** 2 < 1
    water = ((b > r * 1.08) & (g > r * 1.05) & (g > 90)) | ((r > 175) & (g > 190) & (b > 195))
    ys, xs = np.nonzero((curtains | basin) & water)
    return ys, xs, basin[ys, xs]


def fountain_motion(scene, t):
    ys, xs, basin = plaza_water()
    pixels = np.array(scene)
    # Highlights fall down the curtains and ripple across the basin.
    dy = np.rint(2 * np.sin(xs * .29 + ys * .31 - t * 7))
    dx = np.rint(3 * np.sin(ys * .8 + xs * .12 - t * 4))
    sy = np.clip(ys + np.where(basin, 0, dy).astype(int), 0, H - 1)
    sx = np.clip(xs + np.where(basin, dx, 0).astype(int), 0, W - 1)
    pixels[ys, xs] = pixels[sy, sx]
    return Image.fromarray(pixels)


@lru_cache(maxsize=1)
def plaza_leaves():
    rgb = np.asarray(image_asset("scenes/juniper-square.png"))[:, :, :3].astype(np.int16)
    r, g, b = rgb.transpose(2, 0, 1)
    yy, xx = np.indices((H, W))
    ys, xs = np.nonzero((g > r * 1.04) & (g > b * 1.25) & (g > 65) & ((yy < 210) | (yy > 280)))
    return ys, xs, rgb[ys, xs]


def plaza_light(scene, t):
    ys, xs, rgb = plaza_leaves()
    pixels = np.array(scene)
    light = .10 * np.sin(xs * .12 + ys * .075 - t * 2.0)
    pixels[ys, xs, :3] = np.clip(rgb * (1 + light[:, None]), 0, 255).astype(np.uint8)
    return Image.fromarray(pixels)


@lru_cache(maxsize=1)
def plaza_foreground():
    mask = Image.new("L", (W, H))
    draw = ImageDraw.Draw(mask)
    draw.polygon([(0, 247), (37, 247), (55, 270), (86, 285), (145, 301),
                  (236, 338), (260, 359), (0, 359)], fill=255)
    draw.polygon([(639, 247), (603, 247), (585, 270), (554, 285), (495, 301),
                  (404, 338), (380, 359), (639, 359)], fill=255)
    return mask


class Morning:
    def draw(self, t: float) -> Image.Image:
        scene = image_asset("scenes/juniper-square.png").copy()
        sky_motion(scene, t, "plaza")
        scene = fountain_motion(scene, t)
        scene = plaza_light(scene, t)

        # Walk along one clear paved lane. Feet stay on the same ground
        # line and never enter the foreground flower beds.
        foreground = scene.copy()
        for name, start, speed, ground in (("walker-right", 105, 7.7, 276),
                                          ("walker-left", 535, -7.7, 286),
                                          ("walker-right", 160, 5, 296)):
            x = round(start + speed * max(0, min(t, 51)))
            direction = "right" if speed > 0 else "left"
            phase = (int(t * 3) + int(start)) % 4
            place(scene, f"walk-{direction}-{phase}", (x - 13, ground - 40), (26, 40))
        scene.paste(foreground, (0, 0), plaza_foreground())
        return scene
