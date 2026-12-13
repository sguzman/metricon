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

## Fixed-camera verification
CI run 49137588952 on 3b9b784: Python and x86_64-linux Nix passed, 46 tests. Camera-transform source regression and stationary anchor pixel regression passed, along with independent ambient motion checks. Downloaded artifacts 16685902742 (Pulse) and 16685778441 (expanded), both SHA-256 matched the CI metadata (bd8300225632f0961701e142506dc52d2faacc7f5ae4cc056c830f5c8bfc0e44 and 95fb4647257bb20d36ed421e7adfb16962870849bd40f167b4b773d73d385c7c respectively). Independently decoded all three MP4s: 48/49/51 seconds, 1440/1470/1530 frames, matching H.264 and stereo AAC durations. Exposed-region pixel changes >8 RGB levels at midpoint pairs 0.5s apart: Pulse 3.129/5.431/3.820/7.959%, Breakout 3.455/3.662/4.369/2.988%, Atlas 2.811/1.488/4.405/1.366%. All twelve exceed 0.5%. Visually inspected 12 decoded midpoint frames in a contact sheet, buildings retain positions, HUD values and disclosures visible. This is sampled verification, not exhaustive frame analysis or subjective listening. Soundtrack, HUD and editorial code unchanged; cyclists added to Morning. ARM64 remains unverified.
