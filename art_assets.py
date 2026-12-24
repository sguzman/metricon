"""Load generated pixel art, with base64 asset support for GitHub text storage."""
from __future__ import annotations

import base64
from functools import lru_cache
from io import BytesIO
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent / "assets" / "pixel-art"


@lru_cache(maxsize=64)
def image_asset(relative: str) -> Image.Image:
    path = ROOT / relative
    if path.exists():
        source = path
    else:
        encoded = path.with_name(path.name + ".b64")
        if not encoded.exists():
            raise FileNotFoundError(f"pixel-art asset missing: {relative}")
        source = BytesIO(base64.b64decode(encoded.read_bytes(), validate=True))
    with Image.open(source) as image:
        return image.convert("RGBA").copy()


@lru_cache(maxsize=128)
def sprite(name: str, width: int, height: int) -> Image.Image:
    return image_asset(f"sprites/{name}.png").resize((width, height), Image.Resampling.NEAREST)


def place(scene: Image.Image, name: str, xy: tuple[int, int], size: tuple[int, int]) -> None:
    image = sprite(name, *size)
    scene.paste(image, xy, image)


def framed_panel(content: Image.Image, background: tuple[int, int, int, int]) -> Image.Image:
    """Keep all content inside the painted frame's reserved border."""
    width, height = content.size
    panel = Image.new("RGBA", content.size, background)
    panel.alpha_composite(image_asset("ui/panel-frame.png").resize(content.size, Image.Resampling.NEAREST))
    inset = (round(width * .88), round(height * .88))
    panel.alpha_composite(content.resize(inset, Image.Resampling.LANCZOS),
                          ((width - inset[0]) // 2, (height - inset[1]) // 2))
    return panel


@lru_cache(maxsize=8)
def png_data_uri(relative: str) -> str:
    buffer = BytesIO()
    image_asset(relative).save(buffer, format="PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")
