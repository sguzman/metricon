# C05-R — Music-first production implementation

The default CLI is now `produce.py`, with no narration or speech synthesizer dependency. The previous narrated renderer is retained as inert historical source in `archive/narrated-prototype.py.txt` (also available in Git history). It is not executed by CI or the new pipeline. Narration may be reconsidered only after owner approval.

## Three original instrumental auditions
- **Morning Current** (`morning`): 94 BPM, electric-key-style FM tones, soft pad, round bass, gentle percussion.
- **Blue Hour** (`blue_hour`): 76 BPM, airy pad, slower melodic phrases and less percussion.
- **Coastal Air** (`coastal`): 106 BPM, more rhythmic keys, light percussion and brighter voicings.

These are original procedural sketches, not recordings of existing weather-channel themes. All notes, synthesis, rhythm and arrangement are defined in soundscape.py, with no samples, imported MIDI, third-party recordings, vocals or network access. No external music asset/license is needed for these experimental renders; repository licensing and any final commercial rights clearance remain owner decisions. These sketches are not approved final soundtracks. Morning is the provisional audition bed for all three videos to isolate visual differences. Other options are delivered as 24-second M4A auditions. The synth is deliberately lightweight; actual musical quality requires listening.

## Visual design
Four self-contained cards per series: opening conditions, numerical evidence, context and source/limitations. The text and numbers are visible without audio, not speech captions. Evidence is recomputed from the fictional manifest. Reading-time hold durations, restrained fades, persistent fictional labels and time strip. No automatic publication. Captions of speech are unnecessary because there is no speech; timeline.json provides screen-copy access and evidence references.

## Reproduce
```sh
nix develop
python metricon.py fixture > fixture.json
python metricon.py analyze fixture.json --as-of 2026-01-04T00:00:00Z > analysis.json
python editorial.py fixture.json analysis.json --series pulse > pulse.json
python produce.py fixture.json analysis.json pulse.json output/pulse --style morning
python soundscape.py output/blue-hour.wav --style blue_hour --seconds 24
nix flake check --no-update-lock-file
```

CI emits three MP4s, SVGs, timelines, thumbnails, metadata, media QA and three instrumental auditions. Technical verification passed; see record below. Final track, musical sophistication, pacing, visual legibility and overall creative direction are not yet owner-approved. No live data or upload authorization.

## Verification
Python and x86_64-linux Nix CI both passed in run 49063915017 on 764fd4b. All 33 tests passed. Video artifact 16654714164 SHA-256 939df702f5de3a5fc5e4b6ea486d1a9416219dc5515edc7151cb039eac1b8bb5 and auditions artifact 16655241993 SHA-256 d838ea59ef9336215c38ea743bf51b97dd6b8eb9ee042a46987d3d12e71b14c2 were downloaded and digests matched. Independently probed all six media files: Pulse 48s, Breakout 49s, Atlas 51s; each H.264 1280x720 30fps plus stereo AAC of matching duration; all three M4A auditions 24s stereo AAC. Decoded mean volumes -16.3 dBFS (videos), -16.4 to -16.5 dBFS (auditions); sample peaks -3.6 dBFS for all six. Extracted video midpoint frames for all four scenes per pilot, assembled and visually inspected a 1280x612 contact sheet: no obvious overlap/clipping at sampled frames; visible evidence, source/limitations and fictional labels. No speech generation active. Subjective sound quality, mobile readability, full-length editing feel and final track selection remain owner QA; no claim of listening evaluation. ARM64 untested.
