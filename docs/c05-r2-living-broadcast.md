# C05-R2 — Living broadcast / tranche A

Owner feedback, 2026-12-13: all three original instrumental sketches were good; the revised videos still looked like slideshows. Owner wants compelling continuous living movement, potentially a different city in each episode with time/weather and beautiful pixel-art surroundings underneath a statistical HUD. Owner approved pursuing the proposed bounded tranche. No soundtrack replacement or mandatory narration. Keep the earlier artifacts and songs.

## M01 — Motion grammar
One persistent world, no full-screen card replacements, no black fades between story beats. Scene time never resets. Fixed stationary viewpoint, multiple independent ambient motions throughout (rain, train, road traffic, animated lights, clouds and water). Ambient motion must continue during reading holds. HUD is separate from environment; header and source/timing persist. Context modules slide/fade in and out while the city remains visible. Animate bars as presentation progress, not a false live change; numeric values always show the actual observation. Stable readable holds, no rapid flashing, no decorative distortion of figures.

## M02 — Backdrop families
- Rainy Neon Night (implemented in tranche A): imaginary dense waterfront city, elevated railway, layered skyline, wet avenue, rain, water reflections. Original procedural pixel art; no reference photograph, trademark, or real geography claim.
- Coastal Dusk (design only): amber twilight, ferry routes, harbor structures, reflected water, slow cloud movement.
- Bright Morning Downtown (design only): pale blue daylight, warm architectural accents, trams, clouds and pedestrians.
Use distinct depth layers. All time and weather labels must state that they are simulated until a separate real-city/weather sourcing gate is approved. Actual city identity and factual weather/time are not claimed by this pilot.

## M03 — HUD
Persistent header: series, simulated city name/time/weather, fictional-data label. Persistent footer: watchlist scope and UTC as-of, elapsed progress. Left-side semi-opaque modules, city visible at right and behind. Modules use high-contrast type and exact evidence-derived values; chart axis uses zero baseline. Opening conditions, cohort comparison, difference insight, limitations. No narration, no speech captions. Evidence and text included in timeline.

## M04 — One flagship pilot
The Pulse / Rainy Neon Night. Continuous original Morning Current bed (owner praised the music sketches, no final selection yet). 48s target, 1280x720, 30fps. One continuous pixel world at 320x180 scaled nearest-neighbor plus full-resolution HUD.
0–8s: establish city and current conditions.
8–23s: three-cohort comparison; staged bar fills.
23–35s: activity gap; selected-sample caveat.
35–48s: source, 24-hour window, limitations.
Visual transition envelope leaves the world visible; no cut to another backdrop. No information relies on audio.

## Acceptance
Evidence recomputation and fixture-only guard; continuous motion in independent regions during holds; persistent overlays; visible numbers and scope; city weather/time explicitly simulated; video and music durations agree; H.264/AAC; source and limitations readable. Test deterministic frames, motion within each hold, HUD entry/hold states, exact evidence and tamper rejection. Inspect actual video samples and measure background-region changes, then owner reviews full motion quality. Pixel-art beauty, pacing, atmosphere and anti-slideshow feel are subjective, not established by tests. Do not port the other series until this pilot is approved. No live data, external asset licensing commitments or publication. M05 is held behind owner review.

## Verification
Python and x86_64-linux Nix CI passed in run 49125301163 on 5e1cecc; 38 tests passed. Artifact 16680728166 (4,543,197 bytes) downloaded, SHA-256 verified: 283b2f8fa929ee64b6ab1915908d657673f3c825a5fac67e5f54f1d19fb77d6b. Independently probed MP4: 48 seconds, 1440 frames, H.264 1280x720 at 30fps, stereo AAC 48 seconds. Decoded audio mean -16.3 dBFS, peak -3.6 dBFS. Original Morning Current preserved, no speech. Independently decoded pairs of frames 0.5 seconds apart at 4, 15.5, 29, 41.5 seconds. In unobstructed right-hand city region x800–1279/y155–639, percentage of pixels with maximum RGB channel difference >8: 3.11%, 5.42%, 3.69%, 7.90%. This confirms actual encoded background changes in each sampled hold, not aesthetic quality. Inspected four renderer preview frames: legible sampled HUD, no obvious overlap, exact fixture values 960/560/160 and gap 800, source/coverage and simulated city/time/weather labels visible. Simple procedural city art, one persistent camera view and left-hand HUD panel remain limitations; full-motion aesthetic and mobile readability require owner review. ARM64 unverified.

## Owner acceptance and next tranche
Owner review, 2026-12-13: enthusiastically accepted the living animated backdrop with a separate HUD information layer as the desired visual grammar. Owner noted the Pulse prototype does not yet show all desired information, and recognized the distinct programming targets as the way to broaden coverage. This approves the flagship creative direction and releases M05, not final content coverage, a public brand, a specific final soundtrack, real-data permissions, or publication.

M05 bounded expansion: preserve the accepted Pulse pilot; implement Coastal Dusk and Bright Morning Downtown as distinct continuously animated environments; adapt the HUD to the existing evidence-linked Breakout Watch and Cultural Atlas manifests. Use the existing original instrumental tracks provisionally, no narration. Render and verify those two pilots and batch creative QA. Keep all city/time/weather labels simulated and all observations fictional. Do not add new editorial series, live data acquisition, actual forecasts, or publishing in M05. The broader programming slate remains queued/gated as previously defined.

## M05 implementation
See [expanded living pilots](m05-expanded-living.md). The two new worlds and HUDs are implemented; CI and artifact inspection pending. The accepted Pulse implementation is unchanged.

## Updated motion rule (supersedes earlier drift language)
Owner review 2026-12-13: enthusiastically accepted Breakout and Atlas visuals/music and the living HUD grammar; broader information coverage is expected in later programming targets. Rejected parallax/camera motion: buildings must not move. Fixed viewpoint for every environment, architecture, skyline, mountains, roads, rails, poles and tree trunks stationary; birds, people, vehicles, boats, water, clouds, precipitation, wind-driven foliage/flags, lights and HUD may move independently. No zoom, pan, drift or parallax. Preserve accepted palettes, songs, HUD, evidence and pacing.

## Fixed-camera verification
CI run 49137588952 on 3b9b784: Python and x86_64-linux Nix passed, 46 tests. Camera-transform source regression and stationary anchor pixel regression passed, along with independent ambient motion checks. Downloaded artifacts 16685902742 (Pulse) and 16685778441 (expanded), both SHA-256 matched the CI metadata (bd8300225632f0961701e142506dc52d2faacc7f5ae4cc056c830f5c8bfc0e44 and 95fb4647257bb20d36ed421e7adfb16962870849bd40f167b4b773d73d385c7c respectively). Independently decoded all three MP4s: 48/49/51 seconds, 1440/1470/1530 frames, matching H.264 and stereo AAC durations. Exposed-region pixel changes >8 RGB levels at midpoint pairs 0.5s apart: Pulse 3.129/5.431/3.820/7.959%, Breakout 3.455/3.662/4.369/2.988%, Atlas 2.811/1.488/4.405/1.366%. All twelve exceed 0.5%. Visually inspected 12 decoded midpoint frames in a contact sheet, buildings retain positions, HUD values and disclosures visible. This is sampled verification, not exhaustive frame analysis or subjective listening. Soundtrack, HUD and editorial code unchanged; cyclists added to Morning. ARM64 remains unverified.
