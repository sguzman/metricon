# C02 observation core

Run from repository root:
```sh
nix develop
python -m unittest -v
mkdir -p runs
python metricon.py fixture > runs/fixture.json
python metricon.py validate runs/fixture.json
python metricon.py analyze runs/fixture.json --as-of 2026-01-04T00:00:00Z > runs/analysis.json
nix flake check
```
No dependencies beyond Python standard library. The Nix input is pinned by flake.lock, extracted from the successful CI artifact.

Schema v1: top-level schema_version, mode, observations. Each observation has kind, fictional id, cohort, UTC observed_at, counts with explicit null for unknown; videos reference channel_id. Exact metrics: channel views/subscribers/videos; video views/likes. Entity identity cannot change, duplicates rejected, nonnegative integer counts only. 60/300 unique entity caps. Nine fictional channels and nine fictional videos over four days: 72 observations. No external input collection, network or real identifiers.

Analysis uses the last two observations at or before explicit as-of time. Rates normalize elapsed hours to days; percentage requires positive baseline. Missing, stale, no baseline and decreasing counts excluded from growth rates; signed deltas retained for diagnosis. Stale threshold default 36 hours. Cohort means are unweighted eligible channel view-delta rates, not unique audiences or representative platform statistics; show observed and eligible denominators. No ranking or forecasting yet. Reports preserve both observation timestamps for evidence.

Verification: Python unit tests, CLI smoke and x86_64-linux Nix check passed in [run 49043849740](https://github.com/sguzman/metricon/actions/runs/49043849740). Artifact digest matched; lockfile persisted. aarch64 build and post-persistence CI remain unverified; no live capability enabled. The CLI is an offline prototype, not a security boundary for untrusted arbitrary JSON or a data-rights enforcement system.
