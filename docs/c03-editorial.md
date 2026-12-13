# C03 — Editorial intelligence

Offline only. No network, API-derived data, uploads, LLM dependency or scheduler. The user-facing brand remains unset. Drafts are short editorial prototypes rather than final 2–4 minute productions; C04/C05 will expand the visual/narrative treatment.

## Run
```sh
mkdir -p runs
python metricon.py fixture > runs/fixture.json
python metricon.py analyze runs/fixture.json --as-of 2026-01-04T00:00:00Z > runs/analysis.json
for series in pulse breakout atlas; do
  python editorial.py runs/fixture.json runs/analysis.json --series "$series" > "runs/$series.json"
done
python -m unittest -v
nix flake check --no-update-lock-file
```

## Deterministic rules
All usable observations must span the exact same 24-hour UTC window ending at as_of, be non-stale, nondecreasing and have complete view counts. Cohort stories require at least three channels and eligible evidence for every known channel in the cohort as of that time. No extrapolation. Pulse: highest-minus-lowest cohort average >=200 views/channel and highest/lowest >=1.5 with positive lowest average. Breakout: at least 150 new views and 15% increase; select largest percentage then absolute delta then lexical ID. This is a screen, not a historical anomaly detector. Atlas: animation watchlist within-group range >=100 views. These provisional thresholds are illustrative, not calibrated. Skip if insufficient material. All manifests carry source and analysis canonical SHA-256 fingerprints, exact metric pointers, raw values and timestamps, segment evidence links and human-review/disabled-publication flags. Recompute analysis and reject any discrepancy. Evidence links are machine-readable; scripts include fictional disclosure and sampling caveats.

## Expected fixture
Pulse: mean daily view deltas 160, 560, 960 across three channels each. Breakout: fiction-video-2-0, 920 to 1130 views (+210, 22.8%). Atlas: three animation channels, 900 to 1020 additional views (range 120). These values were confirmed in the generated CI artifact. Do not interpret as real data.

## Acceptance
Three distinct draft manifests, deterministic evidence, no-material skips, missing/stale evidence skips, tamper rejection, no live mode. Python and Nix CI run all tests and generate manifests; artifact attached for inspection. C03 verified: [CI run 49048319149](https://github.com/sguzman/metricon/actions/runs/49048319149) passed Python and Nix jobs. Downloaded artifact 16648636504, matched SHA-256 46dc8bcbd93c0e4ac11eccc9f6e15b13e76f77884cbd48dba3461fbcf8482f7b, parsed all three drafts and inspected narration. Atlas 3 evidence entries/8 segments; Breakout 1/5; Pulse 9/7. ARM64 and final audiovisual treatment remain unverified. No publication approved.
