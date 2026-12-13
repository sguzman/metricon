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

CI emits three MP4s, SVGs, timelines, thumbnails, metadata, media QA and three instrumental auditions. Acceptance pending CI and artifact inspection. Final track, musical sophistication, pacing, visual legibility and overall creative direction are not yet owner-approved. No live data or upload authorization.
