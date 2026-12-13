# C05-R2 — Living broadcast / tranche A

Owner feedback, 2026-12-13: all three original instrumental sketches were good; the revised videos still looked like slideshows. Owner wants compelling continuous living movement, potentially a different city in each episode with time/weather and beautiful pixel-art surroundings underneath a statistical HUD. Owner approved pursuing the proposed bounded tranche. No soundtrack replacement or mandatory narration. Keep the earlier artifacts and songs.

## M01 — Motion grammar
One persistent world, no full-screen card replacements, no black fades between story beats. Scene time never resets. Slow depth-dependent camera drift, multiple independent ambient motions throughout (rain, train, road traffic, animated lights, clouds and water). Ambient motion must continue during reading holds. HUD is separate from environment; header and source/timing persist. Context modules slide/fade in and out while the city remains visible. Animate bars as presentation progress, not a false live change; numeric values always show the actual observation. Stable readable holds, no rapid flashing, no decorative distortion of figures.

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
