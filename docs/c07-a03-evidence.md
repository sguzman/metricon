# A03 — Application evidence pack (draft, not submitted)

## Applicant-facing request
Metricon is an independent editorial observatory that presents the activity of selected YouTube creator communities as a music-first animated information broadcast. It is not affiliated with YouTube. Public branding is undecided. The software is currently synthetic-only. Repository: https://github.com/sguzman/metricon.

Request permission for a limited analytics client with a manually curated sample of up to 60 channels and 300 videos; one daily snapshot initially, seven-day trial, no additional quota requested. Request separate clarification on the exact permitted metrics, historical retention (proposed 90 days for later model validation, only if approved), public audiovisual presentation and archived videos. Do not request private creator analytics or inferred audience demographics. No data is sold or transferred to third parties in the current prototype. Future public output must be separately authorized.

## Data flow and trust boundaries
Current verified flow: built-in fictional fixture -> fail-closed mock quota controller -> local SQLite with access-time purge -> fictional observation schema -> reproducible analysis -> evidence-linked editorial manifest -> original instrumental, fixed-camera living-city video. The storage API can return the fixture schema; the existing rendering workflow uses generated fixture files directly, not a production database integration.

Proposed future flow (not implemented): official API -> isolated credential-bearing collector -> minimum necessary statistics/metadata -> expiring private storage -> approved metric-specific calculation -> human-reviewed evidence manifest -> approved display surface only. No raw API payload, credentials, or real derived data in public Git or public CI. Archive/thumbnail/description/transcript handling must be approved before use; no assumption that deleting a database row deletes a published video.

## Requested metric registry
All formulas below are proposed for permission review; not assertions of permission. Use matched timestamps, explicit sample definitions, missingness and denominators. No cross-source joins or inferred demographics.

| Program | Proposed measures | Conditions |
|---|---|---|
| Pulse | current reported views, subscribers, public video counts; 24h delta = end-start; watchlist mean of eligible channel view deltas | aggregation and display clarification; view counts not unique viewers; channel video count delta is not upload flow |
| Breakout Watch | video delta; daily rate = delta / elapsed days; percent = 100 delta / positive starting count | no anomaly claim until validated historical comparison; exclude missing/decreasing counts from positive-growth screen |
| The Climb | seven-day subscriber delta and relative growth by declared starting size band | rounded/hidden subscriber values; rank within watchlist only; thresholds and size-band definition pending |
| Cultural Atlas | selected community counts, matched-window range = max-min of eligible deltas; descriptive distribution | editorial category classification and aggregate permission; no census or claim of community quality |
| The Forecast | persistence baseline, forecast of permitted count or delta at fixed horizon, prediction interval and rolling error | separate forecasting approval, history rights and model validation; no forecast in current product |
| The Charts | sort permitted raw counts or approved deltas descending, with explicit ties, window, eligibility and coverage | leaderboard amendment and public display clarification |
| Deep Current | historical changes over defined windows, seasonality and concentration only if permitted | parked; historical and aggregate rights needed |

## Retention and deletion proposal
Seven-day pilot retention from observation time, shorter if required. Later 90-day statistical history only with express permission; no automatic 36-month retention. Minimum metadata refreshed/deleted under applicable rules. Planned real deletion workflow: stop reacquisition upon revocation where required; delete related raw/derived records, cached copies and affected exports; track affected published assets and correct/remove them under approved terms. Backup expiry and restoration safeguards must be tested before live use. No indefinite archive rights assumed.

## Draft privacy and deletion notice (not a deployed policy)
The current prototype processes synthetic observations only; it does not connect to YouTube accounts, request OAuth tokens or collect viewer personal data. A future authorized service would access minimum permitted public creator/video statistics through official endpoints, explain purposes and retention, restrict access, and provide a contact for correction/deletion requests. Actual operator identity, contact, hosting, service providers, applicable legal disclosures and deletion response process must be completed before launch. Do not publish this placeholder as a final privacy policy.

## Evidence inventory
- Code and verified CI: https://github.com/sguzman/metricon/actions/runs/49146438024 — 60 tests, Python and x86_64-linux Nix passed.
- Storage controls: docs/c07-a02-storage.md; acquisition.py; test_acquisition.py.
- Synthetic visual evidence: fixed-camera Pulse and expanded pilots from https://github.com/sguzman/metricon/actions/runs/49137588952/artifacts/16685902742 and https://github.com/sguzman/metricon/actions/runs/49137588952/artifacts/16685778441 ; archives include preview PNG screenshots and synthetic labels. Artifact links expire; regenerate from pinned source if needed. No real API screenshots exist.
- Existing sample presentation and owner acceptance: docs/c06-qa.md; docs/c05-r2-living-broadcast.md.

## Control status
Verified mock-only: all six real capabilities denied; fixture caps, null counts, duplicate prevention, persistent daily budget, exact seven-day expiry, access-time purge, cascade deletion, generic error output. SQLite secure_delete is enabled, not proof of forensic deletion. Mock clock and UTC quota reset are simulation choices.
Not implemented/verified: live HTTP or OAuth/API-key setup, actual provider quota reset/error handling, unattended purge, persistent revocation tombstones, backup/export deletion, real-data lineage and production integration, privacy notice deployment, public correction/removal, final license/brand, ARM64 verification. Do not claim compliance certification.

## Questions for approval
1. Which named formulas, cohort classifications and rankings may be used under the analytics amendment?
2. May authorized findings appear in public YouTube videos and associated thumbnails/descriptions, and how must expiry, corrections and deletion apply to archives?
3. May permitted historical data be retained for 90 days to validate nonfinancial statistical forecasts? Are forecast intervals and community-level aggregation allowed?
4. What specific attribution, refresh and display obligations apply to this client?
5. Is the public synthetic-only repository and local/private collector deployment acceptable?

## A04 owner/account checklist
Official entry point: https://developers.google.com/youtube/data/guides/quota_and_compliance_audits . Confirm current form requirements before submission. Applicant identity/contact, project ID, account ownership, exact deployed client surfaces, final privacy policy URL and required audit materials are missing. Do not invent them. Owner must authorize submission and any account/credential creation separately; never request secrets in chat or commit them. Do not start A05 until applicable permissions and explicit trial authorization exist.

## Account setup update
Project ID metricon-observatory confirmed. Restricted API key stored by owner; never share it. Numeric project number still needed. Official form inspection 2026-12-13 identified required primary access URL, publicly accessible privacy policy and end-to-end screencast for an internal tool without demo credentials. The request-type mismatch (quota increase vs requested re-audit) remains unresolved; do not submit inaccurate answers.

## Durable collection requirement
See [watchlist persistence](c07-watchlist-persistence.md). Cloud project number confirmed. No live data acquisition or submission.
