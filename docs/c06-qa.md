# C06 — Batched owner review (music-first revision)

Status: owner reviewed prior music-first pilots. Music liked; static slideshow presentation rejected. C05-R2 living Pulse prototype is now the required review target after technical verification. The old bundle below is historical. The narrated C05 bundle is superseded, not a required review.

## Current bundle
- CI: https://github.com/sguzman/metricon/actions/runs/49063915017
- [Three revised pilots](https://github.com/sguzman/metricon/actions/runs/49063915017/artifacts/16654714164) — four self-contained cards each, Morning Current provisional instrumental bed, no narration.
- [Three instrumental auditions](https://github.com/sguzman/metricon/actions/runs/49063915017/artifacts/16655241993) — 24 seconds each: Morning Current, Blue Hour, Coastal Air.
- Artifacts expire March 13, 2027; regenerate using docs/c05-r-music-first.md if needed.

## One review
1. Listen to the three auditions: which, if any, feels like pleasant weather-channel background music? Reject all if necessary; procedural sketches are not final music.
2. Watch the revised pilots: judge chart legibility, visual pacing, presentation and whether music and visuals feel cohesive. All facts should be understandable muted.
3. Report major changes, if any. Final voice remains undecided and off; no need to decide on narration now.

## Verification record
Python and x86_64-linux Nix CI both passed in run 49063915017 on 764fd4b. All 33 tests passed. Video artifact 16654714164 SHA-256 939df702f5de3a5fc5e4b6ea486d1a9416219dc5515edc7151cb039eac1b8bb5 and auditions artifact 16655241993 SHA-256 d838ea59ef9336215c38ea743bf51b97dd6b8eb9ee042a46987d3d12e71b14c2 were downloaded and digests matched. Independently probed all six media files: Pulse 48s, Breakout 49s, Atlas 51s; each H.264 1280x720 30fps plus stereo AAC of matching duration; all three M4A auditions 24s stereo AAC. Decoded mean volumes -16.3 dBFS (videos), -16.4 to -16.5 dBFS (auditions); sample peaks -3.6 dBFS for all six. Extracted video midpoint frames for all four scenes per pilot, assembled and visually inspected a 1280x612 contact sheet: no obvious overlap/clipping at sampled frames; visible evidence, source/limitations and fictional labels. No speech generation active. Subjective sound quality, mobile readability, full-length editing feel and final track selection remain owner QA; no claim of listening evaluation. ARM64 untested.

## Boundaries
No final brand, soundtrack, narration, data authorization, publishing or launch decision has been approved. All creator identifiers and figures are fictional. No third-party music assets used. No paid services. Accepting a technical/creative pilot does not authorize live acquisition or publication. After feedback, perform only scoped corrections; preserve earlier historical artifacts and evidence. Do not invent owner feedback.
