# Juniper plaza perspective

The square is a painted 640 × 360 plate with no camera metadata. The following
is an approximate ground-plane calibration for the existing composition.

## Reference

The left bench spans approximately y=205–227. Its 22-pixel back-to-ground
height is treated as 0.9 m. An adult is modeled as 1.7 m tall. The assumed
horizon is y=155. These are estimates, and can be adjusted in environments.py.

For a walker whose feet are at ground coordinate y, the visible height is

    22 × (1.7 / 0.9) × (y − 155) / (227 − 155)

The sprite canvas includes a small transparent margin, so the rendered
canvas height is divided by 0.95. Width follows the source sprite aspect
ratio. The three horizontal lanes use ground coordinates 266, 276 and 286.
Foreground flower beds remain masked over the walkers.

## Review

Compare the walkers with the bench backs and the building entrances at
several timestamps. The projection assumes a level ground plane and a
stationary camera. It does not reconstruct a measured 3D scene.
