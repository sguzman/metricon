# Data feasibility and policy gate — 2026-12-12

## Decision
Do not treat public visibility as permission to retain, transform or republish data. No live collection, derived real metrics, forecasts or real leaderboards have been approved for this project. Build with fictional fixtures. Evaluate exact permitted display, storage, rankings, editorial publication and archival uses before enabling live mode. No scraping or quota sharding as workaround.

## Primary sources
- [Developer policies](https://developers.google.com/youtube/terms/developer-policies), especially III.E.4 and aggregation/display restrictions.
- [Compliance guide](https://developers.google.com/youtube/terms/developer-policies-guide), updated 2026-09-14.
- [Additional derived metrics and storage policies](https://developers.google.com/youtube/terms/derived-metrics-policy).
- [Quota and audits](https://developers.google.com/youtube/data/guides/quota_and_compliance_audits).
- [Quota calculator](https://developers.google.com/youtube/data/determine_quota_cost), updated 2026-12-03.
- [Video resource](https://developers.google.com/youtube/data/reference/rest/v3/videos); [channel resource](https://developers.google.com/youtube/data/reference/rest/v3/channels).
- [Monetization policies](https://support.google.com/youtube/answer/1311392).

The baseline API policies restrict derived data, aggregation, storage and use. An analytics amendment can permit specified leaderboard and derived-metric uses and up to 36 months of certain statistical records for accepted clients. The compliance guide requires an audit/application and approval (available since June 2026); it is not blanket authorization. Forecasts, specific aggregation/classification, redistribution and permanent audiovisual archives require explicit case-specific review; do not assume the amendment covers them. Ordinary non-authorized statistics cannot be retained beyond 30 days under baseline rules; metadata refresh/deletion requirements remain even under the amendment. Do not put raw API data in immutable public Git history.

## Source matrix
| Source | Potential use | Gate |
|---|---|---|
| Data API channels.list | Current reported channel counts | credentials + baseline display/storage review |
| videos.list | Current public counts and metadata | same |
| playlistItems.list | Discover known-channel uploads | same |
| search.list | Candidate discovery, not census | same; pagination, selection bias |
| creator-supplied / licensed records | Opt-in stories and permitted historical evidence | written rights, consent, provenance, separation from API data |
| official published platform reports | Contextual editorial reference | per-document rights and scope; not automatically machine-ingestible |
| legacy local data | Potential historical research | quarantine; origin, terms, expiry, consent, redistribution audit |
| fictional fixtures | software and production tests | enabled; prominent fictional labeling |

No cross-source joining of API data unless explicitly allowed. YouTube Analytics/Reporting API are not a general way to access other channels' private analytics.

## Quota sizing (planning only)
Current official default: 100 search requests/day and 10,000 units/day for remaining ordinary endpoints, plus a separate 100 upload request/day bucket. Actual account quota must be checked; no uploads enabled. Batching up to 50 IDs where documented, 60 channels and 300 videos require about 8 batched statistics requests per snapshot (assuming full batches and one unit each); 24 snapshots would be about 192 units before discovery, playlist scans, retry and pagination costs. Not a throughput guarantee or permission to collect. Initial proposed ceiling 20 search calls and 1,000 other units/day; stop on quota errors, no retries in a tight loop.

## Measurement cautions
Views are not unique people; subscribers may be hidden or rounded; video count is not exact platform upload flow. Counts may fall, videos disappear, metrics change definitions and surfaces differ. Search totals are approximate; discovery is nonrandom. Mark missing values null, never zero. Preserve source definition/era, fetch time in UTC, coverage and relevant format caveats. Do not infer audience demographic or precise Shorts classification from length. No platform-wide claims from selected channels.

## Release controls
Live acquisition, real derived analysis, real historical storage, public-data rendering and publishing are separate opt-in capabilities; all default off. Verify deletion/expiry including caches/backups, secrets isolation, source labels, audit trail and ability to correct/remove publications before activation. Public repository holds code, schemas, fictional fixtures, and rights-cleared editorial work only.
