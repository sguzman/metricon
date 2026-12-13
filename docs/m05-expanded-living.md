# M05 — Two expanded living broadcasts

Preserve the approved Pulse renderer and city source unchanged. Expand only the two existing fictional editorial programs.

| Program | World | HUD | Provisional original music | Duration |
|---|---|---|---|---|
| Breakout Watch | Amber Harbor, coastal dusk | Left, amber; before/after zero-based bars, absolute/relative change | Coastal Air | 49s |
| Cultural Atlas | Juniper Downtown, bright morning | Right, lilac; per-channel bars and range | Blue Hour | 51s |

Coastal animation: cloud banks, water ripples, ferry, sailboat, gulls and slow camera drift. Morning animation: clouds, tree silhouettes, layered buildings, articulated tram, road traffic, pedestrians and birds. Simulated time/weather and fictional statistics explicitly labeled. Continuous environment and separate animated HUD. Values come only from recomputed matching editorial manifests, not guessed figures. No speech, external assets, live acquisition or uploads.

The new code is separate from living.py/city.py to avoid altering the accepted Pulse. Both use its existing font and frame compositing implementation. All three original instrumental tracks are preserved unchanged. Music assignments and fictional city names are provisional implementation choices, not final creative decisions.

Reproduce after fixture/analysis/manifest generation in the pinned devshell:
```sh
python living_more.py fixture.json analysis.json episodes/breakout.json living-expanded/breakout
python living_more.py fixture.json analysis.json episodes/atlas.json living-expanded/atlas
nix flake check --no-update-lock-file
```

Acceptance: Python and pinned Nix checks, exact fixture values, tamper/skip rejection, deterministic distinct environments, motion in exposed city region during all holds, 1280x720 H.264/AAC 30fps and matched durations; inspect encoded frame samples and package both MP4s together for owner review. Subjective aesthetic quality and mobile readability remain human QA. No additional series or policy-gated work in M05. CI/render inspection pending.

## First verification and correction
CI run 49131188241 failed the motion-hold test: 0.247% changed pixels versus the required 0.5%. Python 42/43 passed; renders were not produced. Strengthened independent ambient motion rather than weakening the test. Added series/hold/time diagnostics. Corrected build pending.

## Corrected verification
Run 49132641696 on e248711: Python and x86_64-linux Nix passed, 43 tests passed. Artifact 16683976862 downloaded; SHA-256 matched 09216143eefdacc9fd8aafffb02a0984cd1206e10be32c033382472936754f51. Independently probed both MP4s: Breakout 49s/1470 frames, Atlas 51s/1530 frames, H.264 1280x720 30fps and matching stereo AAC duration. Decoded midpoint pairs 0.5s apart in unobstructed city regions: Breakout 3.486%, 3.626%, 4.327%, 2.987%; Atlas 9.890%, 11.581%, 4.018%, 1.239% of pixels changed by >8 RGB levels. All eight exceed unchanged 0.5% threshold. Inspected 16 decoded frames in contact sheet: no obvious overlap, correct numerical values and fictional/simulated labels visible. Audio synthesis reports peak -3.61 dBFS; subjective listening and full motion quality not independently evaluated. Simple procedural art and fixed panel compositions remain limitations. ARM64 unverified.

## Owner review
Owner review 2026-12-13: enthusiastically accepted Breakout and Atlas visuals/music and the living HUD grammar; broader information coverage is expected in later programming targets. Rejected parallax/camera motion: buildings must not move. Fixed viewpoint for every environment, architecture, skyline, mountains, roads, rails, poles and tree trunks stationary; birds, people, vehicles, boats, water, clouds, precipitation, wind-driven foliage/flags, lights and HUD may move independently. No zoom, pan, drift or parallax. Preserve accepted palettes, songs, HUD, evidence and pacing.
Targeted C06 correction implemented for all three worlds; CI pending. Re-render three videos, verify source-level camera lock and independent ambient-motion checks, inspect decoded frames, supply one review bundle. No content expansion or new live gates.
