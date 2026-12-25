# Scene description language

Metricon uses TOML scene plans in `scene_specs/`. Version 1 describes the
640×360 world canvas. The broadcast HUD is composed separately at 1280×720.

## Plans

| File | Plate | Objects |
| --- | --- | --- |
| `night.toml` | Harbor City | Train, bicycles, cars |
| `dusk.toml` | Bay | Ferry, sailboat |
| `plaza.toml` | Juniper Square | Walkers |

The version 2 `layers` array specifies clear sky, clouds, then birds.
The sky background is fixed. Each cloud references a pixel-art sprite and
specifies its starting x, y, horizontal speed, width and height. Clouds move
as intact sprites and wrap outside the frame. Birds are drawn in front of
clouds. Both layers are clipped to the scene's sky mask so buildings stay
in front. The sun and moon remain fixed.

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

Version 2 controls existing scene-specific renderers. Skyline and foreground
masks, water effects, lighting and HUD layout remain in code. The fixed sky
is repaired from the painted plate at initialization. Cloud shapes come from
the separate `ambient/cloud-*.png` assets. The format cannot yet describe
arbitrary occlusion geometry or camera moves.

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
