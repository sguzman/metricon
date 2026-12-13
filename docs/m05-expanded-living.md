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
