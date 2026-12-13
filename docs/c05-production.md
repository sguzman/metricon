# C05 — Offline audiovisual production

**Historical technical prototype — superseded as creative direction.** The owner corrected the unapproved narration assumption. Existing videos remain verified engineering evidence, not the current review target. See [soundscape direction](audio-direction.md) for C05-R. Renderer still uses narration; conversion pending.

Three complete local fictional pilot MP4s, no API, no uploads and no paid assets. Uses the existing SVG storyboards, offline eSpeak synthetic narration, FFmpeg H.264/AAC rendering, burned captions in a dedicated dark safe-area band plus SRT sidecars, gentle scene fades and restrained Ken Burns movement. A first-frame inspection caught subtitle/chart collisions; the caption band and chart spacing were revised before acceptance. The voice is a technical placeholder, not the final channel voice. No music or third-party footage. DejaVu Sans is a system font for caption rendering; the SVG typography uses sans-serif fallbacks. No font binaries are redistributed.

## Run
```sh
nix develop
python metricon.py fixture > fixture.json
python metricon.py analyze fixture.json --as-of 2026-01-04T00:00:00Z > analysis.json
python editorial.py fixture.json analysis.json --series pulse > pulse.json
python produce.py fixture.json analysis.json pulse.json output/pulse
```
Output: episode.mp4, captions.srt, thumbnail.png, metadata.json, qa.json. Each video contains an opening disclosure, narrated story segments, and source/limitations close. Every claim is recomputed from the fixture and the manifest hash. No arbitrary manifests or non-fictional mode accepted.

## QA
The renderer probes the final file and requires H.264 video, AAC audio, 1280×720, positive duration and audio/video presence. It checks the concatenated timeline against scene durations. Captions are chunked by words, approximately timed from synthetic speech duration; human caption synchronization and pronunciation review remain required. Caption chunks are limited to seven words and placed in a reserved lower safe area beginning at 430 px, separated from the chart and footer. CI checks 30 fps target, media streams, and generates all three videos. Tests cover caption timing, scene selection and SRT construction. Runtime versions recorded in the workflow; exact system package lock for FFmpeg/eSpeak is not pinned. The Nix flake pins nixpkgs revision via flake.lock but ARM64 runtime remains unverified.

## Limitations
Short proof-of-pipeline episodes are not a final production-ready channel identity. Synthetic TTS may sound mechanical; voice, pronunciation, pacing, sound design, intro/outro, transitions, captions and small-screen legibility require human QA in C06. No live data, creator content, copyrighted footage or music. Videos are private CI artifacts only, never published.

## Verified production run
- CI: https://github.com/sguzman/metricon/actions/runs/49056068504 (Python and Nix both passed).
- Video artifact ID 16652175172; SHA-256 c9f304921b736c1aaf41dd487dce8e9955598e27676a77a1aa83777bf287f909.
- Pulse 64.116s, 7 segments, 22 caption cues; Breakout 54.134s, 5 segments, 17 cues; Atlas 66.138s, 8 segments, 19 cues.
- All H.264/AAC, 1280×720, 30/1 fps, with burned-in captions and SRT sidecars. FFmpeg volume check: mean around -21dB; peaks -2.4 to -2.8dB.
- Nine storyboard-derived frames are reused across the scenes. Contact sheet visually inspected; reserved caption area prevents chart collisions in sampled evidence scenes. Human full-length review still required for narration quality, pronunciation, pacing, caption sync and transition feel.
