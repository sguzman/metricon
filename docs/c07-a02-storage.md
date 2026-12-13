# A02 — Offline acquisition and expiring storage

Implemented using the Python standard library and local SQLite. This is an intentionally synthetic contract, not a live adapter or a compliance certification. All six live capabilities must be explicitly false. No credentials, HTTP client, account access, third-party payload import, scheduler or publisher. Only built-in fixture observations are captured. The approved audiovisual assets and editorial programs are unchanged.

## Controls
- Known channel/video count fields only; missing counts become null, not zero. Fixture entity limits are enforced before reserving mock quota.
- Snapshot identity is keyed by kind, ID and UTC timestamp. Repeated capture consumes mock budget but does not duplicate rows.
- Seven-day expiry from observation timestamp (chosen conservative prototype value); exact expiry boundary is inclusive. All reads, captures, quota operations and deletions enforce a persistent nondecreasing mock clock and purge expired records. Explicit purge is also available.
- Delete an entity and all its dependent video rows. No permanent tombstone; fixture replay can recreate rows, a real deletion/revocation workflow would require a separate design.
- Persistent mock request counters and atomic budget reservation. Separate search and other buckets; 20/1000 ceiling per configured UTC day. UTC reset is a test simplification, not the actual provider quota-reset rule. The combined channel/video request count is reserved atomically in the other bucket; endpoint-level accounting and error handling will be reviewed before live mode.
- New local database mode 0600, secure_delete=ON, DELETE journaling. Logical removal and SQLite secure-delete setting are not a guarantee of forensic erasure, backup deletion or filesystem encryption. Existing file permissions, concurrent untrusted directory access, OS security, crash recovery, backups and exports require deployment review. No unattended purge service: data is purged on access or explicit purge only.
- CLI outputs allowlisted events, aggregate usage counts and generic errors, not raw records, secrets, exception strings or credentials. CLI input parsing is not a security boundary; never put credentials in arguments. No arbitrary data export via CLI. The Python API read() is only for fictional tests.
- No live data in CI or Git. Keep local database under ignored runs/ or private/ (including journals). No policy approval implied by these controls.

## Run (fictional clock, January 2026)
```sh
mkdir -p runs
python acquisition.py runs/mock.sqlite --now 2026-01-01T00:00:00Z capture --at 2026-01-01T00:00:00Z
python acquisition.py runs/mock.sqlite --now 2026-01-02T00:00:00Z capture --at 2026-01-02T00:00:00Z
python acquisition.py runs/mock.sqlite --now 2026-01-08T00:00:00Z purge
python acquisition.py runs/mock.sqlite --now 2026-01-08T00:00:00Z inspect
python -m unittest -v test_acquisition
```
Expected: 18 observations per fixture day, two mock units per capture; Jan 1 expires on Jan 8, Jan 2 remains. Use a fresh database for another simulation. Do not use wall clock to run this demonstration.

## Verification
14 new test cases: denied capabilities/limits, null values, persistence/expiry, access-time purge, cascaded deletion, deduplication, budgets and reset, separate search budget, unsupported endpoints, future/expired snapshots and clock rollback, entity caps, batch planning, redacted errors and no secret-like entity persistence. Existing Python and pinned Nix checks run all tests. Verified CI run 49146438024 on 85e836d: all 60 Python tests passed, including 14 acquisition tests; x86_64-linux Nix full pipeline passed. No live requests or credentials. ARM64 unverified. A03 remains next after successful verification; live gates remain closed.
