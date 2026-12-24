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
def sunlit_leaves():
    base = np.asarray(image_asset("scenes/town-morning.png"))[:, :, :3].astype(np.int16)
    r, g, b = base.transpose(2, 0, 1)
    yy, xx = np.indices((H, W))
    green = (g > r * 1.04) & (g > b * 1.25) & (g > 65)
    green &= (yy < 245) & ((xx < 285) | (xx > 355))
    ys, xs = np.nonzero(green)
    return ys, xs, base[ys, xs]


def leaf_light(scene, t):
    # A breeze moves patches of sunlight across the painted leaves.
    ys, xs, rgb = sunlit_leaves()
    pixels = np.array(scene)
    light = .12 * np.sin(xs * .12 + ys * .075 - t * 2.4)
    pixels[ys, xs, :3] = np.clip(rgb * (1 + light[:, None]), 0, 255).astype(np.uint8)
    return Image.fromarray(pixels)


@lru_cache(maxsize=96)
def angled_tram(width):
    source = image_asset("sprites/tram-oblique.png")
    height = round(width * source.height / source.width)
    tram = source.resize((width, height), Image.Resampling.NEAREST)
    # Shear along the rails while keeping the tram's vertical edges upright.
    rise = round(width * .18)
    tram = tram.transform((width, height + rise), Image.Transform.AFFINE,
                          (1, 0, 0, .18, 1, -rise), Image.Resampling.NEAREST)
    return tram, height, rise


class Morning:
    def draw(self, t: float) -> Image.Image:
        scene = image_asset("scenes/town-morning.png").copy()
        sky_motion(scene, t, "juniper")
        scene = leaf_light(scene, t)

        # A shallow oblique track recedes toward the right. The tram shrinks
        # along the same line as the rails, with its wheel base on the track.
        x = -180 + min(1, max(0, t / 51)) * 980
        width = max(70, min(300, round(215 / max(.65, 1 + .0018 * x))))
        tram, height, rise = angled_tram(width)
        xy = (round(x - width / 2), round(331 - .18 * x - height - rise / 2))
        scene.paste(tram, xy, tram)

        # Pedestrians follow the far sidewalk, which also recedes rightward.
        for name, start, speed in (("walker-right", -45, 9), ("walker-left", 690, -8),
                                   ("walker-right", 105, 8)):
            px = start + speed * t
            if not -35 < px < 675:
                continue
            scale = 1 / max(.8, 1 + .0018 * px)
            height = round(29 * scale)
            width = round(height * .53)
            foot = round(267 - .095 * px + math.sin(t * 8) * .6)
            place(scene, name, (round(px - width / 2), foot - height), (width, height))
        return scene
