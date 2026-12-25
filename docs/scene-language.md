# Scene description language

Metricon uses TOML scene plans in `scene_specs/`. Version 1 describes the
640×360 world canvas. The broadcast HUD is composed separately at 1280×720.

## Plans

| File | Plate | Objects |
| --- | --- | --- |
| `night.toml` | Harbor City | Train, bicycles, cars |
| `dusk.toml` | Bay | Ferry, sailboat |
| `plaza.toml` | Juniper Square | Walkers |

The `layers` array specifies painted sky followed by birds. The sky moves
horizontally at the specified pixels per second. Birds have horizontal speed,
a vertical position, size and a small bob amplitude. Birds are composited in
front of the sky, with skyline clipping. The sun and moon are held fixed by
the scene masks.

## Objects and depth

Objects are drawn in list order. Harbor requires train, bicycles, then cars.
The train passes behind the fixed foreground mask. Car wheels use the existing
rolling animation. Bay boats use waterline clipping. Juniper walkers use
ground-plane sizing and are occluded by the foreground planting mask.
Positions and sizes are measured in scene pixels. Speeds are pixels per second.

Train positions use `offset`, `speed`, `bottom`, `width` and `height`.
Bicycles use `offset`, `speed` and `top`. Cars additionally use `width` and
`height`. Boats use `offset` as the starting center x, plus `speed`,
`waterline`, `width` and `height`. Walkers use signed `speed`, starting
`offset`, `ground`, `direction` and `pose`.

## Boundaries

Version 1 controls existing scene-specific renderers. Skyline and foreground
masks, painted plate pixels, wheel animation, water effects, lighting and HUD
layout remain in code. The sky artwork is still baked into each plate and
translated by the renderer. The format cannot yet describe arbitrary new
assets, independent cloud shapes, arbitrary occlusion geometry or camera moves.

## Validation

Run `python -m unittest test_scene_language test_scene_depth` from the repository
root. Scene plans are validated on load. Unsupported scene types, diagonal
motion, reversed sky/bird layers, mismatched plates and invalid numeric
motion are rejected. Tests cannot establish visual quality by themselves.

## Still previews

Run `python preview_scene.py night night-preview.png` from the repository root.
Replace `night` with `dusk` or `plaza`. The default sheet shows 0, 20 and
40 seconds. Supply `--times 5 15 25` to choose other times. The sheets use the
same world renderers and scene plans as the videos, without the broadcast HUD.
