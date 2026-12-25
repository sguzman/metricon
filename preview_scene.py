"""Export still previews from the same scene plans used by the video renderers."""
import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from city import City
from environments import Coast, Morning
from scene_language import load_scene

SCENES = {"night": City, "dusk": Coast, "plaza": Morning}


def preview(kind, times):
    load_scene(kind)  # Fail before rendering if the plan is invalid.
    renderer = SCENES[kind]()
    frames = [renderer.draw(t).convert("RGB") for t in times]
    # Labels live outside the scene pixels.
    sheet = Image.new("RGB", (1280, len(frames) * 754), "#17202e")
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default(size=22)
    for i, (t, frame) in enumerate(zip(times, frames)):
        y = i * 754
        draw.text((16, y + 6), f"{kind}.toml  |  t = {t:g}s", fill="white", font=font)
        sheet.paste(frame.resize((1280, 720), Image.Resampling.NEAREST), (0, y + 34))
    return sheet


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("scene", choices=SCENES)
    parser.add_argument("output", type=Path)
    parser.add_argument("--times", type=float, nargs="+", default=[0, 20, 40])
    args = parser.parse_args()
    if any(t < 0 or t > 51 for t in args.times):
        parser.error("times must be between 0 and 51 seconds")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    preview(args.scene, args.times).save(args.output)


if __name__ == "__main__":
    main()
