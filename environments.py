"""Pixel-art waterfront and street scenes with depth-aware movement."""
from functools import lru_cache
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from art_assets import image_asset, place
from ambient import sky_motion
from scene_language import load_scene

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


@lru_cache(maxsize=8)
def waterline_visibility(waterline):
    ys, xs = water_area()
    row = np.zeros((1, W), dtype=np.uint8)
    row[0, xs[ys == waterline]] = 255
    return Image.fromarray(row).resize((W, H), Image.Resampling.NEAREST)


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

        # Broadside boats stay at fixed waterlines. The shoreline hides
        # their hulls and cabins as they pass behind the waterfront.
        for obj in load_scene("dusk")["objects"]:
            name, waterline = obj["sprite"], obj["waterline"]
            size = (obj["width"], obj["height"])
            x = round(obj["offset"] + obj["speed"] * max(0, min(t, 51)))
            previous = scene.copy()
            place(scene, name, (x - size[0] // 2, waterline - size[1]), size)
            scene = Image.composite(scene, previous, waterline_visibility(waterline))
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


# Measured on the 640x360 plaza plate. The left bench spans y=205..227.
# Heights are approximate because the painted scene has no camera metadata.
BENCH_FOOT_Y = 227
BENCH_PIXEL_HEIGHT = 22
BENCH_BACK_HEIGHT_M = .9
WALKER_HEIGHT_M = 1.7
PLAZA_HORIZON_Y = 155
WALKER_VISIBLE_FRACTION = .95


def walker_size(ground_y):
    """Project a standing adult from the bench's ground plane to this lane."""
    at_bench = BENCH_PIXEL_HEIGHT * WALKER_HEIGHT_M / BENCH_BACK_HEIGHT_M
    depth_ratio = (ground_y - PLAZA_HORIZON_Y) / (BENCH_FOOT_Y - PLAZA_HORIZON_Y)
    height = round(at_bench * depth_ratio / WALKER_VISIBLE_FRACTION)
    return round(height * 44 / 68), height


class Morning:
    def draw(self, t: float) -> Image.Image:
        scene = image_asset("scenes/juniper-square.png").copy()
        sky_motion(scene, t, "plaza")
        scene = fountain_motion(scene, t)
        scene = plaza_light(scene, t)

        # Level, horizontal lanes on the ground plane. Pedestrians enter
        # and leave outside the frame, with foreground planting in front.
        foreground = scene.copy()
        for obj in load_scene("plaza")["objects"]:
            direction, start, speed = obj["direction"], obj["offset"], obj["speed"]
            ground, offset = obj["ground"], obj["pose"]
            x = round(start + speed * max(0, min(t, 51)))
            width, height = walker_size(ground)
            if x + width / 2 < 0 or x - width / 2 > W:
                continue
            phase = (int(t * 4) + int(offset)) % 4
            place(scene, f"walk-{direction}-{phase}",
                  (x - width // 2, ground - height), (width, height))
        scene.paste(foreground, (0, 0), plaza_foreground())
        return scene
