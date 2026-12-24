# Pixel-art inventory

Metricon now uses generated pixel-art assets for illustrated scenes, moving
objects, celebratory effects and broadcast panel decoration. Python handles
scene timing, asset placement and compositing. It no longer draws those
illustrations from primitives.

## Programs and visual assets

| Program | Scene art | Moving assets | Data overlay |
| --- | --- | --- | --- |
| The Pulse | Generated night waterfront | Metro train and four cars | Exact watchlist labels, counts and bars |
| Breakout Watch | Generated sunset harbor | Ferry, sailboat, cargo launch and gulls | Exact before/after values and percentage |
| Cultural Atlas | Generated morning city | Tram, cyclists, pedestrian and gulls | Exact channel comparisons and range |
| The Charts | Generated night waterfront | Metro, cars and generated fireworks | Exact community leaderboard and subscriber milestone |
| Three-card storyboard | Matching generated scene plate per program | Static scene plate | Exact data and source cards |

## Asset categories

- **Environment plates:** `scenes/city-night.png`, `scenes/coast-dusk.png`,
  and `scenes/town-morning.png`.
- **Transport and people:** transparent sprites in `sprites/` for trains,
  street traffic, ferry and smaller boats, tram, cyclists, pedestrian, and
  gulls.
- **Celebration:** `../fireworks/` contains the generated firework animation
  frames used for subscriber level-ups; `ui/level-up-badge.png` supplies the
  milestone banner frame.
- **Broadcast decoration:** `ui/panel-frame.png` supplies the HUD-card frame;
  `ui/broadcast-rails.png` supplies the shared header and footer ornament.

## Exact data graphics

Numbers, labels, and chart bars stay generated from the fictional data at render
time so the artwork cannot change a value or misstate a comparison. These are
information graphics. Illustration, environmental objects, decorative panel
frames and effects use generated pixel-art image assets.

## Rendering and review

`art_assets.py` loads the PNG assets and supports the repository's base64 PNG
fallback. The three environment renderers use generated scene and sprite art;
`living.py`, `living_more.py`, and `programming_video.py` composite the HUD and
exact data layers. Review current video outputs against `qa.json` and the
preview frames. Publication remains disabled pending human review and any
external API approval.
# Scene motion and placement

The city uses left-facing cars moving left and places metro wheels on the
viaduct surface. The morning tram follows the perspective of the tracks.
Generated cloud sprites drift behind skyline masks, and two generated gull
poses alternate in flight. Night scenes vary the brightness of existing warm
window pixels independently by facade. The level-up text is centered within
the painted badge's clear interior.
