# Campaign roadmap

This is a finite, stage-gated plan. Later campaigns remain queued; complete each acceptance gate before activating dependencies. No paid subscriptions, production publishing or live credentials are implied.

| ID | Campaign | Deliverable and acceptance | Status |
|---|---|---|---|
| C00 | Charter/bootstrap | Scope, editorial slate, rights policy, durable state | Complete |
| C01 | Legacy inventory & source feasibility | Bounded inventory of old YouTube projects; rights/coverage matrix; decision log on permitted baseline vs amendment | Complete (triage; live gate remains) |
| C02 | Fixture observation core | Reproducible local CLI, Nix devshell, schema + validation, deterministic fictional data; tests of missing, duplicate and stale observations | Complete |
| C03 | Editorial engine | Fixture-only evidence-linked episode manifests, materiality gate and three distinct scripts | Complete |
| C04 | Broadcast visual identity | Motion/typography prototypes, 16:9 template, accessible charts and source/time cards, candidate public name audit | Complete (prototype; final QA pending) |
| C05 | Audiovisual pipeline | Reproducible offline render via FFmpeg or equivalent, captions, licensed assets, three local pilot videos | M05 expanded pilots technically verified |
| C06 | Pilot quality assurance | Automated checks plus one batched owner review; corrections process; explicit launch decision | Fictional prototype accepted; minor bicycle polish queued; launch not authorized |
| C07 | Live data permission & bounded acquisition | Verified authorization/terms and credentials; retention purge tests; 7-day limited sampling trial if separately approved | Preparatory work active; live gate closed |
| C08 | Creator discovery & leaderboards | Permitted cohort comparisons, size bands, threshold and missingness controls; no hostile gamification | Gated |
| C09 | Forecasting | Permitted historical source; persistence baseline, rolling backtests, intervals, reliability and no leakage | Gated |
| C10 | Publishing & operational pilot | Approved brand, private/unlisted upload test, human approval, idempotency and rollback; no auto-publication | Gated |
| C11 | Cadence and expansion | Observe pilot performance; justify cadence, operating cost and new watchlists; review after fixed 30-day season | Parked |

## C05-R — Owner-directed audiovisual correction
Implement the bounded music-first, voice-free revision described in [audio direction](audio-direction.md). Preserve C00–C04 and historical C05 verification. Narration must not become a default or requirement without explicit approval. Regenerate three fictional pilots before asking for batched C06 QA. No live or publication scope expansion.

## C05-R2 — Living broadcast
Owner approved bounded tranche A: M01 motion grammar, M02 environment families, M03 HUD and M04 one flagship Pulse pilot. See [specification](c05-r2-living-broadcast.md). Owner accepted flagship direction on 2026-12-13; M05 expansion released. M05 bounded expansion: preserve the accepted Pulse pilot; implement Coastal Dusk and Bright Morning Downtown as distinct continuously animated environments; adapt the HUD to the existing evidence-linked Breakout Watch and Cultural Atlas manifests. Use the existing original instrumental tracks provisionally, no narration. Render and verify those two pilots and batch creative QA. Keep all city/time/weather labels simulated and all observations fictional. Do not add new editorial series, live data acquisition, actual forecasts, or publishing in M05. The broader programming slate remains queued/gated as previously defined. Retain original music; no narration, live data, or publication.

## C01 bounded tranche
Inventory at most 15 likely repositories first: prioritize Mercata and the YouTube-statistics family, schema, collection, storage and visualization. Read README and top-level tree only initially; no bulk data downloads or execution. Record links, purpose, language, potential reuse, source provenance/rights unknowns, and disposition (reuse/adapt/reference/quarantine). No automatic import. Stop at 15 or once core roles are covered. Audit current platform policy and propose the cheapest compliant route to a real pilot; if approval is required, prepare an application draft but do not submit. Continue fixture work independently of external approval.

## Definition of done
An item is complete only with durable artifacts and available verification; mark untested honestly. Update STATE.md at each tranche boundary. Avoid re-running completed work. Keep owner decisions separate from routine implementation. End the first campaign sequence at the pilot gate; no indefinite scope expansion.

## C07 preparatory tranche
See [permission readiness](c07-readiness.md). A01–A03 offline preparation authorized by continuation; A04–A05 remain gated.
