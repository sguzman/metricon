# C06 — Living broadcast creative review

Status: flagship living Pulse technically verified; owner motion/art direction review required. Owner liked the original music sketches and rejected slideshow presentation. Prior bundles superseded for visual QA.

## Current review artifact
- CI: https://github.com/sguzman/metricon/actions/runs/49125301163
- ZIP: https://github.com/sguzman/metricon/actions/runs/49125301163/artifacts/16680728166
- Extract episode.mp4 and play locally. Includes four previews, timeline, evidence, and QA JSON. Artifact expires March 13, 2027. Regenerate with `python living.py fixture.json analysis.json episodes/pulse.json living-pulse` using pinned Nix environment and the existing fixture-generation procedure.

## Review actual motion
Watch the full 48 seconds. Is the city alive, is the art compelling, does the HUD feel integrated rather than a new slide, and does motion remain interesting during reading holds? Assess city depth, lighting, movement, pacing, readability and the soundtrack relationship. The simpler city design and one persistent HUD composition are provisional, not final. No need to repeat previous music audition. Record any specific improvements; do not port other series until owner approves the flagship direction.

## Technical evidence
Python and x86_64-linux Nix CI passed in run 49125301163 on 5e1cecc; 38 tests passed. Artifact 16680728166 (4,543,197 bytes) downloaded, SHA-256 verified: 283b2f8fa929ee64b6ab1915908d657673f3c825a5fac67e5f54f1d19fb77d6b. Independently probed MP4: 48 seconds, 1440 frames, H.264 1280x720 at 30fps, stereo AAC 48 seconds. Decoded audio mean -16.3 dBFS, peak -3.6 dBFS. Original Morning Current preserved, no speech. Independently decoded pairs of frames 0.5 seconds apart at 4, 15.5, 29, 41.5 seconds. In unobstructed right-hand city region x800–1279/y155–639, percentage of pixels with maximum RGB channel difference >8: 3.11%, 5.42%, 3.69%, 7.90%. This confirms actual encoded background changes in each sampled hold, not aesthetic quality. Inspected four renderer preview frames: legible sampled HUD, no obvious overlap, exact fixture values 960/560/160 and gap 800, source/coverage and simulated city/time/weather labels visible. Simple procedural city art, one persistent camera view and left-hand HUD panel remain limitations; full-motion aesthetic and mobile readability require owner review. ARM64 unverified.

## Boundaries
All city/weather/time labels illustrative; all statistical data fictional. Narration off. No final brand, track, live collection or upload approval. M05 expansion is held for creative feedback.
