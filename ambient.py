"""Animate generated pixel sprites and the existing light pixels in scene plates."""
from functools import lru_cache
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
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
    if kind == "plaza":
        rgb = np.asarray(image_asset("scenes/juniper-square.png"))[:, :, :3].astype(np.int16)
        r, g, b = rgb.transpose(2, 0, 1)
        yy, xx = np.indices((360, 640))
        sky = (b > r * 1.15) & (b > 125) & (g > 95) & (yy < 82)
        return Image.fromarray(sky.astype(np.uint8) * 255)
    outlines = {
        "night": [(0, 50), (65, 44), (80, 25), (110, 38), (145, 27),
                  (180, 49), (208, 36), (235, 13), (252, 0), (270, 38),
                  (300, 29), (330, 48), (360, 36), (390, 49), (410, 21),
                  (430, 29), (450, 52), (480, 34), (505, 44), (530, 32),
                  (555, 22), (585, 37), (615, 25), (640, 34)],
        "dusk": [(0, 0), (190, 0), (205, 43), (230, 66), (275, 94),
                 (325, 119), (390, 143), (470, 159), (540, 174), (640, 178)],
        "day": [(0, 0), (208, 0), (224, 48), (250, 94), (282, 143),
                (320, 181), (359, 144), (390, 94), (422, 48), (437, 0), (640, 0)],
    }
    mask = Image.new("L", (640, 360))
    line = outlines[kind]
    ImageDraw.Draw(mask).polygon([(0, 0), (640, 0), *reversed(line)], fill=255)
    if kind != "night":
        scene = "coast-dusk.png" if kind == "dusk" else "town-morning.png"
        rgb = np.asarray(image_asset("scenes/" + scene))[:, :, :3].astype(np.int16)
        r, g, b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
        sky = ((r > 85) & (r > g * 1.08) & (b > 65)) if kind == "dusk" else ((b > r * 1.12) & (b > 110) & (g > 90))
        mask = Image.fromarray(np.minimum(np.asarray(mask), sky.astype(np.uint8) * 255))
    # Keep the original sun or moon visible.
    lights = {"night": (511, 5, 550, 41), "dusk": (562, 135, 595, 165),
              "day": (438, 6, 478, 53)}
    ImageDraw.Draw(mask).ellipse(lights[kind], fill=0)
    return mask



@lru_cache(maxsize=1)
def plaza_sky_texture():
    """Separate the connected painted sky from the fixed skyline."""
    from collections import deque
    rgb = np.asarray(image_asset("scenes/juniper-square.png"))[:, :, :3]
    r, g, b = rgb.astype(np.int16).transpose(2, 0, 1)
    candidate = (((b > g + 18) & (b > r + 40) & (b > 115) & (g > 85)) |
                 ((r > 165) & (g > 175) & (b > 185) & (b >= g) & (g >= r - 8)))
    # Keep the roof silhouettes and blue-tiled domes fixed.
    skyline = [(0, 59), (90, 61), (120, 65), (160, 66), (200, 60),
               (240, 64), (285, 62), (320, 59), (330, 52), (336, 43),
               (341, 37), (347, 32), (349, 26), (351, 26), (353, 33),
               (360, 39), (367, 48), (372, 57), (390, 61), (415, 52),
               (440, 55), (475, 59), (505, 59), (513, 51), (519, 44),
               (522, 38), (525, 38), (529, 46), (535, 54), (541, 60),
               (575, 61), (639, 58)]
    limit = np.interp(np.arange(640), *zip(*skyline))
    candidate &= np.arange(360)[:, None] < limit[None, :]
    mask = np.zeros(candidate.shape, dtype=bool)
    queue = deque((0, int(x)) for x in np.flatnonzero(candidate[0]))
    for y, x in queue:
        mask[y, x] = True
    while queue:
        y, x = queue.popleft()
        for ny, nx in ((y-1, x), (y+1, x), (y, x-1), (y, x+1)):
            if 0 <= ny < 90 and 0 <= nx < 640 and candidate[ny, nx] and not mask[ny, nx]:
                mask[ny, nx] = True
                queue.append((ny, nx))
    # Separate the painted clouds from the blue sky. Roof pixels never
    # enter the moving layer, even where the skyline interrupts a row.
    cloud = mask & (r > 140) & (g > 155) & (b >= g) & (b - r < 100)
    blue = np.zeros((90, 3), dtype=np.uint8)
    for y in range(90):
        samples = rgb[y, mask[y] & ~cloud[y]]
        blue[y] = np.median(samples, axis=0) if len(samples) else (65, 155, 240)
    return rgb, mask, cloud, blue



@lru_cache(maxsize=3)
def clean_sky(kind):
    """Remove the painted clouds from the sky before compositing sprites."""
    if kind == "plaza":
        rgb, mask, _, _ = plaza_sky_texture()
    else:
        scene = {"dusk": "coast-dusk.png", "night": "city-night.png"}[kind]
        rgb = np.asarray(image_asset("scenes/" + scene))[:, :, :3]
        mask = np.asarray(sky_mask(kind)) > 0
    # Estimate clear sky across the entire mask, including cloud pixels.
    # Local dark samples retain the sunset's horizontal color gradient.
    channel = 0 if kind == "dusk" else 2
    clean = rgb.copy()
    for y in range(180):
        xs = np.flatnonzero(mask[y])
        if not len(xs):
            continue
        anchors, colors = [], []
        for x in range(0, 641, 24):
            near = xs[abs(xs - x) <= 60]
            if not len(near):
                continue
            samples = rgb[y, near].astype(float)
            level = np.percentile(samples[:, channel], 12)
            dark = samples[abs(samples[:, channel] - level) <= 3]
            anchors.append(x)
            colors.append(np.median(dark, axis=0) if len(dark) else np.median(samples, axis=0))
        if anchors:
            for c in range(3):
                clean[y, xs, c] = np.interp(xs, anchors, np.asarray(colors)[:, c])
    return clean, mask


def drift_painted_sky(scene, t, kind):
    clean, mask = clean_sky(kind)
    pixels = np.array(scene)
    pixels[mask, :3] = clean[mask]
    scene.paste(Image.fromarray(pixels))


def sky_motion(scene, t, kind):
    cloud = {"night": "cloud-night", "dusk": "cloud-dusk", "day": "cloud-day", "plaza": "cloud-day"}[kind]
    if kind in ("plaza", "dusk", "night"):
        drift_painted_sky(scene, t, kind)
        mask = Image.fromarray(clean_sky(kind)[1].astype(np.uint8) * 255)
    else:
        mask = sky_mask(kind)
    clouds = Image.new("RGBA", scene.size)
    # Opaque pixel-art sprites replace the painted clouds entirely.
    for offset, y, speed, width, height in ((30, 2, .85, 100, 32),
                                          (355, 15, .65, 78, 26),
                                          (560, 4, .75, 86, 28)):
        x = round((offset + t * speed) % (640 + width)) - width
        clouds.paste(ambient_sprite(cloud, width, height), (x, y))
    clouds.putalpha(Image.fromarray(np.minimum(np.asarray(clouds.getchannel("A")), np.asarray(mask))))
    scene.alpha_composite(clouds)
    # Birds are composited above clouds so their silhouettes remain visible.
    birds = Image.new("RGBA", scene.size)
    for offset, y, speed, size in ((125, 28, 11, 17), (410, 43, 8, 13),
                                    (630, 20, 10, 15)):
        x = round((offset - t * speed) % 690) - 25
        wing = "gull-up" if int(t * 4 + offset) % 2 else "gull-down"
        bob = round(2 * math.sin(t * 1.7 + offset))
        birds.paste(ambient_sprite(wing, size, round(size * .75)), (x, y + bob))
    birds.putalpha(Image.fromarray(np.minimum(np.asarray(birds.getchannel("A")), np.asarray(mask))))
    scene.alpha_composite(birds)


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
    selected = np.zeros(base.shape[:2], dtype=bool)
    for x0, y0, x1, y1 in zones:
        selected |= warm & (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)
    # Connected warm pixels form individual panes. Give each pane its own
    # schedule so an entire facade never switches off at once.
    remaining = set(zip(*np.nonzero(selected)))
    ys, xs, phases, periods = [], [], [], []
    while remaining:
        seed = remaining.pop()
        stack, component = [seed], [seed]
        while stack:
            y, x = stack.pop()
            for neighbor in ((y-1, x), (y+1, x), (y, x-1), (y, x+1)):
                if neighbor in remaining:
                    remaining.remove(neighbor)
                    stack.append(neighbor)
                    component.append(neighbor)
        if len(component) < 3:
            continue
        cy = sum(p[0] for p in component) // len(component)
        cx = sum(p[1] for p in component) // len(component)
        code = ((cx * 73856093) ^ (cy * 19349663)) & 0xffff
        period = 12 + (code % 1100) / 100
        phase = ((code * 37) % 1000) / 1000 * period
        for y, x in component:
            ys.append(y); xs.append(x); phases.append(phase); periods.append(period)
    return base, tuple(np.asarray(v) for v in (ys, xs, phases, periods))


def window_lights(scene, t):
    base, (ys, xs, phases, periods) = night_windows()
    pixels = np.array(scene)
    clock = (t + phases) % periods
    # Brief fades at each switch keep the lights calm during playback.
    off = np.clip(np.minimum(clock / .45, (periods * .27 - clock) / .45), 0, 1)
    rgb = base[ys, xs, :3].astype(float)
    dark = rgb * .13 + np.array([5, 12, 24])
    pixels[ys, xs, :3] = np.clip(rgb * (1 - off[:, None]) + dark * off[:, None], 0, 255)
    return Image.fromarray(pixels)

