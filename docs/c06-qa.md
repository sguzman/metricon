# C06 — Living broadcast creative review

Status: flagship living Pulse technically verified and owner creative direction accepted; M05 expansion next. Owner liked the original music sketches and rejected slideshow presentation. Prior bundles superseded for visual QA.

## Current review artifact
- CI: https://github.com/sguzman/metricon/actions/runs/49125301163
- ZIP: https://github.com/sguzman/metricon/actions/runs/49125301163/artifacts/16680728166
- Extract episode.mp4 and play locally. Includes four previews, timeline, evidence, and QA JSON. Artifact expires March 13, 2027. Regenerate with `python living.py fixture.json analysis.json episodes/pulse.json living-pulse` using pinned Nix environment and the existing fixture-generation procedure.

## Review actual motion
Watch the full 48 seconds. Is the city alive, is the art compelling, does the HUD feel integrated rather than a new slide, and does motion remain interesting during reading holds? Assess city depth, lighting, movement, pacing, readability and the soundtrack relationship. The simpler city design and one persistent HUD composition are provisional, not final. No need to repeat previous music audition. Record any specific improvements; do not port other series until owner approves the flagship direction.

## Technical evidence
Python and x86_64-linux Nix CI passed in run 49125301163 on 5e1cecc; 38 tests passed. Artifact 16680728166 (4,543,197 bytes) downloaded, SHA-256 verified: 283b2f8fa929ee64b6ab1915908d657673f3c825a5fac67e5f54f1d19fb77d6b. Independently probed MP4: 48 seconds, 1440 frames, H.264 1280x720 at 30fps, stereo AAC 48 seconds. Decoded audio mean -16.3 dBFS, peak -3.6 dBFS. Original Morning Current preserved, no speech. Independently decoded pairs of frames 0.5 seconds apart at 4, 15.5, 29, 41.5 seconds. In unobstructed right-hand city region x800–1279/y155–639, percentage of pixels with maximum RGB channel difference >8: 3.11%, 5.42%, 3.69%, 7.90%. This confirms actual encoded background changes in each sampled hold, not aesthetic quality. Inspected four renderer preview frames: legible sampled HUD, no obvious overlap, exact fixture values 960/560/160 and gap 800, source/coverage and simulated city/time/weather labels visible. Simple procedural city art, one persistent camera view and left-hand HUD panel remain limitations; full-motion aesthetic and mobile readability require owner review. ARM64 unverified.

## Boundaries
All city/weather/time labels illustrative; all statistical data fictional. Narration off. No final brand, track, live collection or upload approval. M05 is released for the two existing fictional series; expanded pilots require review.

## Owner feedback
Owner review, 2026-12-13: enthusiastically accepted the living animated backdrop with a separate HUD information layer as the desired visual grammar. Owner noted the Pulse prototype does not yet show all desired information, and recognized the distinct programming targets as the way to broaden coverage. This approves the flagship creative direction and releases M05, not final content coverage, a public brand, a specific final soundtrack, real-data permissions, or publication.

M05 bounded expansion: preserve the accepted Pulse pilot; implement Coastal Dusk and Bright Morning Downtown as distinct continuously animated environments; adapt the HUD to the existing evidence-linked Breakout Watch and Cultural Atlas manifests. Use the existing original instrumental tracks provisionally, no narration. Render and verify those two pilots and batch creative QA. Keep all city/time/weather labels simulated and all observations fictional. Do not add new editorial series, live data acquisition, actual forecasts, or publishing in M05. The broader programming slate remains queued/gated as previously defined.

## Current review target — M05
Flagship direction approved. Review both expanded videos in [artifact 16683976862](https://github.com/sguzman/metricon/actions/runs/49132641696/artifacts/16683976862), extract breakout/episode.mp4 and atlas/episode.mp4. Assess visual distinction, city movement, readable HUD, soundtrack fit. No repeat Pulse review required. Run 49132641696 on e248711: Python and x86_64-linux Nix passed, 43 tests passed. Artifact 16683976862 downloaded; SHA-256 matched 09216143eefdacc9fd8aafffb02a0984cd1206e10be32c033382472936754f51. Independently probed both MP4s: Breakout 49s/1470 frames, Atlas 51s/1530 frames, H.264 1280x720 30fps and matching stereo AAC duration. Decoded midpoint pairs 0.5s apart in unobstructed city regions: Breakout 3.486%, 3.626%, 4.327%, 2.987%; Atlas 9.890%, 11.581%, 4.018%, 1.239% of pixels changed by >8 RGB levels. All eight exceed unchanged 0.5% threshold. Inspected 16 decoded frames in contact sheet: no obvious overlap, correct numerical values and fictional/simulated labels visible. Audio synthesis reports peak -3.61 dBFS; subjective listening and full motion quality not independently evaluated. Simple procedural art and fixed panel compositions remain limitations. ARM64 unverified.

## Owner review and targeted correction
Owner review 2026-12-13: enthusiastically accepted Breakout and Atlas visuals/music and the living HUD grammar; broader information coverage is expected in later programming targets. Rejected parallax/camera motion: buildings must not move. Fixed viewpoint for every environment, architecture, skyline, mountains, roads, rails, poles and tree trunks stationary; birds, people, vehicles, boats, water, clouds, precipitation, wind-driven foliage/flags, lights and HUD may move independently. No zoom, pan, drift or parallax. Preserve accepted palettes, songs, HUD, evidence and pacing.

Targeted C06 correction implemented for all three worlds; CI pending. Re-render three videos, verify source-level camera lock and independent ambient-motion checks, inspect decoded frames, supply one review bundle. No content expansion or new live gates.
