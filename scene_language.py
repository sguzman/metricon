"""Declarative scene plans for Metricon. Coordinates use the 640x360 scene canvas."""
from pathlib import Path
import math
from functools import lru_cache
import tomllib

ROOT = Path(__file__).resolve().parent / "scene_specs"
KINDS = {"night": "city-night.png", "dusk": "coast-dusk.png",
         "plaza": "juniper-square.png"}


@lru_cache(maxsize=3)
def load_scene(name):
    if name not in KINDS:
        raise ValueError(f"unknown scene {name!r}")
    with (ROOT / f"{name}.toml").open("rb") as f:
        spec = tomllib.load(f)
    validate_scene(spec, name)
    return spec


def validate_scene(spec, name):
    if set(spec) != {"version", "kind", "plate", "layers", "objects"} or spec["version"] != 2:
        raise ValueError("unsupported scene format")
    if spec["kind"] != name or spec["plate"] != KINDS[name]:
        raise ValueError("scene and plate must match the supported skyline mask")
    layers = spec["layers"]
    if [layer.get("type") for layer in layers] != ["clear_sky", "clouds", "birds"]:
        raise ValueError("expected clear sky, clouds, then foreground birds")
    sky, clouds, birds = layers
    if sky != {"type": "clear_sky"}:
        raise ValueError("clear sky must use the scene's fixed background")
    if set(clouds) != {"type", "axis", "actors"} or clouds["axis"] != "horizontal":
        raise ValueError("clouds must travel horizontally")
    if not isinstance(clouds["actors"], list):
        raise ValueError("cloud actors must be a list")
    for actor in clouds["actors"]:
        if set(actor) != {"sprite", "x", "y", "speed", "width", "height"}:
            raise ValueError("invalid cloud fields")
        if actor["sprite"] not in ("cloud-day", "cloud-dusk", "cloud-night"):
            raise ValueError("unknown cloud sprite")
        for key in ("x", "y", "speed", "width", "height"):
            value = actor[key]
            if type(value) not in (int, float) or not math.isfinite(value):
                raise ValueError(f"invalid cloud {key}")
        if actor["speed"] < 0 or actor["width"] < 1 or actor["height"] < 1 or not 0 <= actor["y"] < 180:
            raise ValueError("invalid cloud motion or dimensions")
    if set(birds) != {"type", "axis", "actors"} or birds["axis"] != "horizontal":
        raise ValueError("birds must travel horizontally")
    if not isinstance(birds["actors"], list):
        raise ValueError("actors must be a list")
    for actor in birds["actors"]:
        if set(actor) != {"x", "y", "speed", "size", "bob"}:
            raise ValueError("invalid bird fields")
        if any(type(actor[k]) not in (int, float) or not math.isfinite(actor[k])
               for k in actor):
            raise ValueError("bird values must be finite numbers")
        if actor["speed"] < 0 or actor["size"] < 2 or actor["bob"] < 0:
            raise ValueError("invalid bird dimensions or motion")
        if not 0 <= actor["y"] < 180:
            raise ValueError("bird must be in the sky region")

    allowed = {"night": {"train", "bicycle", "car"},
               "dusk": {"boat"}, "plaza": {"walker"}}[name]
    fields = {"train": {"type", "sprite", "offset", "speed", "bottom", "width", "height"},
              "bicycle": {"type", "sprite", "offset", "speed", "top"},
              "car": {"type", "sprite", "offset", "speed", "top", "width", "height"},
              "boat": {"type", "sprite", "offset", "speed", "waterline", "width", "height"},
              "walker": {"type", "direction", "offset", "speed", "ground", "pose"}}
    if not isinstance(spec["objects"], list):
        raise ValueError("objects must be a list")
    for obj in spec["objects"]:
        kind = obj.get("type")
        if kind not in allowed or set(obj) != fields[kind]:
            raise ValueError("unsupported object or fields")
        for key in fields[kind] - {"type", "sprite", "direction"}:
            value = obj[key]
            if type(value) not in (int, float) or not math.isfinite(value):
                raise ValueError(f"invalid {kind} {key}")
        if kind == "walker":
            if obj["direction"] not in ("left", "right") or not 0 <= obj["ground"] < 360:
                raise ValueError("invalid walker lane")
        elif not isinstance(obj["sprite"], str) or not obj["sprite"] or "/" in obj["sprite"]:
            raise ValueError("invalid sprite name")
        if "width" in obj and (obj["width"] <= 0 or obj["height"] <= 0):
            raise ValueError("invalid object dimensions")
    if name == "night":
        order = {"train": 0, "bicycle": 1, "car": 2}
        depths = [order[obj["type"]] for obj in spec["objects"]]
        if depths != sorted(depths):
            raise ValueError("night objects must be ordered train, bicycles, cars")
