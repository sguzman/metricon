"""Render a fictional community leaderboard and subscriber milestone segment."""
import argparse
import json
import os
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from city import City
from metricon import COHORTS
from programming import fixture_catalog, report, season_fixture

W, H, FPS, DURATION = 1280, 720, 30, 32
FONT_DIR = Path(os.environ.get("METRICON_FONT_DIR", "/usr/share/fonts/truetype/dejavu"))
NOW = "2026-01-04T00:00:00Z"
BEATS = ((0, 6, "Community briefing"), (6, 17, "Community leaderboard"),
         (17, 25, "Subscriber level-up"), (25, 32, "Sources and scope"))


def evidence():
    fixture = season_fixture()
    catalog = fixture_catalog(fixture)
    result = report(fixture, NOW)
    cohort = COHORTS[1]
    leaders = result["leaderboards"][cohort]["daily_views"][:4]
    events = [(ident, e) for ident, levels in result["subscriber_levels"].items()
              for e in levels["milestones"] if e["date"] == NOW and catalog[ident]["cohort"] == cohort]
    if not leaders or not events:
        raise ValueError("fixture lacks matching board or confirmed milestone")
    ident, event = sorted(events, key=lambda pair: (-pair[1]["to_level"], pair[0]))[0]
    return dict(as_of=NOW, cohort=cohort, leaders=leaders, milestone=dict(channel=ident,
                **event, subscribers=result["channel_counts"][ident]["subscribers"]),
                observed=result["communities"][1]["observed"], fictional=True)


def short(ident):
    return "Channel " + ident.removeprefix("fiction-channel-")


def ease(x):
    x = max(0, min(1, x))
    return x*x*(3-2*x)


class Renderer:
    def __init__(self, data=None):
        self.data = data or evidence()
        self.city = City()
        self.fonts = {(size, bold): ImageFont.truetype(
            str(FONT_DIR / ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")), size)
            for size in (20, 24, 28, 32, 38, 48, 62) for bold in (False, True)}

    def text(self, d, xy, text, size=28, color="#F5F3EB", bold=False):
        d.text(xy, str(text), font=self.fonts[size, bold], fill=color)

    def frame(self, t):
        if not 0 <= t < DURATION:
            raise ValueError("time outside segment")
        bg = self.city.draw(t).resize((W, H), Image.Resampling.NEAREST).convert("RGBA")
        layer = Image.new("RGBA", (W, H))
        d = ImageDraw.Draw(layer)
        accent, muted = "#43D9CF", "#B6C5D5"
        d.rectangle((0, 0, W, 82), fill=(8, 17, 29, 235))
        self.text(d, (40, 20), "THE CHARTS", 38, accent, True)
        self.text(d, (900, 30), "FICTIONAL DEMO", 24, muted, True)
        idx, (a, b, title) = next((i, beat) for i, beat in enumerate(BEATS)
                                  if beat[0] <= t < beat[1])
        panel = Image.new("RGBA", (760, 500), (9, 20, 33, 235))
        p = ImageDraw.Draw(panel)
        p.rounded_rectangle((0, 0, 759, 499), radius=16, outline=(67, 217, 207, 180), width=2)
        self.text(p, (28, 20), title, 32, accent, True)
        p.line((28, 69, 730, 69), fill="#405267", width=2)
        local = t-a
        if idx == 0:
            self.text(p, (28, 112), "Science & technology", 38, bold=True)
            self.text(p, (28, 174), "Community view growth", 32)
            self.text(p, (28, 234), "Plus a subscriber milestone", 28, muted)
            self.text(p, (28, 400), "Selected fictional watchlist", 24, muted)
        elif idx == 1:
            self.text(p, (28, 80), "Science & technology · 24 hours", 24, muted)
            scale = max(r["value"] for r in self.data["leaders"]) or 1
            for i, row in enumerate(self.data["leaders"]):
                y = 120+i*78
                self.text(p, (28, y), f'{row["rank"]}. {short(row["channel"])}', 28, bold=True)
                self.text(p, (550, y), f'+{row["value"]:,}', 24, accent, True)
                width = round(680*row["value"]/scale*ease((local-i*.25)/1.3))
                p.rectangle((28, y+42, 708, y+51), fill="#344458")
                if width:
                    p.rectangle((28, y+42, 28+width, y+51), fill=accent)
            self.text(p, (28, 447), "Top 4 shown · ties may extend", 20, muted)
        elif idx == 2:
            event = self.data["milestone"]
            self.text(p, (28, 106), short(event["channel"]), 38, bold=True)
            progress = min(1, max(0, (local-.5)/1.5))
            pop = 1 + .14 * max(0, 1-abs(progress-.48)/.52)
            label = f'LEVEL {event["to_level"]}  ·  LEVEL UP!'
            font = self.fonts[48, True]
            box = p.textbbox((0, 0), label, font=font)
            badge_w = round((box[2]-box[0]+56)*pop)
            badge_h = round(78*pop)
            p.rounded_rectangle((28, 170, 28+badge_w, 170+badge_h), radius=14,
                                fill=(26, 53, 66, 255), outline=(67, 217, 207, 255), width=3)
            p.text((48, 184), label, font=font, fill=accent)
            if local > .45:
                # A brief, pixel-sized star burst celebrates the confirmed crossing.
                import math
                colors = ((67,217,207,255),(245,185,76,255),(180,161,248,255))
                cx, cy = 28+badge_w, 170+badge_h//2
                spread = ease(min(1, (local-.45)/.8))
                for k in range(15):
                    angle = 2*math.pi*k/15
                    distance = (24+36*spread)*(1+((k%3)*.12))
                    x, y = round(cx+math.cos(angle)*distance), round(cy+math.sin(angle)*distance)
                    radius = 3 if local < 3.0 else max(0, round(3*(1-(local-3)/1.5)))
                    if radius:
                        p.rectangle((x-radius,y-radius,x+radius,y+radius), fill=colors[k%3])
            self.text(p, (28, 288), f'{event["subscribers"]:,} subscribers', 32)
            self.text(p, (28, 360), "Confirmed on two observations", 28, muted)
            self.text(p, (28, 414), "Subscriber level only", 24, muted)
        else:
            for i, line in enumerate(("Source: synthetic observations", "Selected sample, 20 channels",
                                      "Views are not unique viewers.", "No platform-wide inference.")):
                self.text(p, (28, 110+i*70), line, 28, muted if i > 1 else "#F5F3EB")
        opacity = ease(local/.55)
        panel.putalpha(panel.getchannel("A").point(lambda v: round(v*opacity)))
        layer.alpha_composite(panel, (40+round(20*(1-opacity)), 108))
        d.rectangle((0, 640, W, H), fill=(8, 17, 29, 235))
        self.text(d, (40, 655), "SYNTHETIC DATA  /  2026-01-04 UTC", 24, muted)
        d.rectangle((40, 699, 1240, 703), fill="#344458")
        d.rectangle((40, 699, 40+round(1200*t/DURATION), 703), fill=accent)
        return Image.alpha_composite(bg, layer).convert("RGB")


def render(audio_source, output):
    output = Path(output).resolve()
    output.mkdir(parents=True, exist_ok=True)
    renderer = Renderer()
    with tempfile.TemporaryDirectory() as tmp:
        video = output / "community-charts.mp4"
        log = Path(tmp) / "ffmpeg.log"
        args = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo",
                "-pixel_format", "rgb24", "-video_size", f"{W}x{H}", "-framerate", str(FPS),
                "-i", "pipe:0", "-i", str(Path(audio_source).resolve()), "-map", "0:v:0",
                "-map", "1:a:0", "-c:v", "libx264", "-threads", "2", "-preset", "veryfast",
                "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                "-t", str(DURATION), "-movflags", "+faststart", str(video)]
        with log.open("wb") as err:
            proc = subprocess.Popen(args, stdin=subprocess.PIPE, stderr=err)
            try:
                for n in range(FPS*DURATION):
                    proc.stdin.write(renderer.frame(n/FPS).tobytes())
                    if n % 300 == 0:
                        print(f"Rendered {n}/{FPS*DURATION} frames", flush=True)
                proc.stdin.close()
                if proc.wait():
                    raise RuntimeError("FFmpeg failed")
            except BaseException:
                proc.kill()
                proc.wait()
                raise RuntimeError(log.read_text()[-3000:])
    (output / "evidence.json").write_text(json.dumps(renderer.data, indent=2) + "\n")
    for t in (3, 12, 22, 29):
        renderer.frame(t).save(output / f"preview-{t}.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audio-source", required=True, type=Path,
                        help="existing rights-cleared instrumental or video with audio")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    render(args.audio_source, args.output)
