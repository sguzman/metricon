# C04 visual system — prototype tranche

Three original 1280×720 SVG cards per series: opening, evidence, source/limitations. Chart values come from recomputed matching fictional manifests; no arbitrary figures, external assets, or public channel name. Zero-based bars, visible numeric labels, sample sizes, 24-hour UTC window, persistent fictional label, accessible SVG title/description. Midnight/paper palette and distinct cyan/amber/lilac accent by series; colors never sole encoding. DejaVu Sans system font preference, fallback sans-serif. No font files redistributed. Font consistency and license notices for future packaged video rendering must be verified in C05. Local HTML preview offers manually triggered 350ms entry transition and reduced-motion mode; not final motion/video. SVG geometry and text sizes are designed for 16:9 and mobile scaling, but actual rasterized legibility, overflow and appearance require inspection; no claim of passing visual QA yet.

Run after C03 generation:
```sh
python broadcast.py runs/fixture.json runs/analysis.json runs/pulse.json runs/visuals/pulse
# Open runs/visuals/pulse/index.html in a local browser.
```
Repeat for breakout and atlas. CI produces nine SVGs and three local HTML previews as an artifact. XML, determinism, numeric evidence, tampering, skip and preview tests. The template supports only up to six rows in a panel; larger watchlists need pagination/selection before expansion. No actual video or live data.

## Name screening — 2026-12-12
Preliminary public web queries for exact candidate phrases with YouTube/channel/podcast/media qualifiers. No handle reservation or definitive trademark clearance.
- The Upload Current: no clear exact-name media brand in returned results; generic upload-interface phrase noise. Preferred provisional candidate because it communicates YouTube activity and the weather metaphor.
- Creator Front: no clear exact media brand in returned results; generic creator/marketing noise; weaker distinctiveness.
- Signal Weather: literal weather app/icon association (https://apkpure.net/signal-weather-icons/com.droid27.weather.icons.signal); avoid confusion with real meteorology.
- The Internet Forecast: adjacent existing tagline at https://techweather.fyi/s/youtube?month=2026-11 ; avoid.
Search visibility is limited; handles, domains and trademarks not established. Keep all public channel names unset; owner decision later. No account changes.

## Verification
CI run https://github.com/sguzman/metricon/actions/runs/49053185677 completed successfully. Artifact 16650377152 contains nine SVGs and three local HTML previews; downloaded archive digest matched f8d8aa42955d36a172536898f7de7fa572988aa16c38d24b406358a1ff77af2e. All nine frames rasterized at 400×225 with CairoSVG and inspected in a 1200×675 montage. No obvious text clipping or overlap in these fixtures. Footer typography is small at reduced size; refine during C05. Browser animation, packaged font consistency and human visual QA remain outstanding. C04 prototype gate closed, not final production design approval.
