# Draft — YouTube analytics use-case application (not submitted)

Project: Metricon (repository: https://github.com/sguzman/metricon). Independent editorial observatory; channel branding pending. No affiliation claimed.

Proposed use: a small, transparent analytics client studying public video/channel activity in manually curated creator watchlists. The initial pilot is at most 60 channels and 300 videos; no claim of platform-wide coverage. We propose time-bounded observation, creator discovery, clearly scoped growth rankings and potentially forecast validation. We seek clarification and permission before any public audiovisual publication or storage beyond baseline limits.

Data: public statistics and minimum metadata through official Data API endpoints. No private analytics, scraped payloads, API quota sharding or inferred demographics. Planned ceiling 20 search calls and 1,000 other quota units/day, with rate limits and stop on quota exhaustion. No quota increase requested at this stage. Actual account quota and credentials to be provided only after owner approval.

Requested permissions: specific growth/velocity metrics and size-cohort rankings; limited historical statistics retention needed for backtesting (propose initial 90 days, not automatically 36 months); clarify whether community aggregate measures and prediction intervals are permissible. Ask explicitly whether publishing derived findings in YouTube videos, descriptions, thumbnails and a correction-capable archive is allowed, and under what expiry/deletion and branding constraints. If excluded, disable those features.

Planned controls (not implemented yet): segregated expiring storage, explicit source definitions and UTC timestamps, deletion/refresh jobs and tests, credential isolation, no raw payload in public Git, data minimization, no personal profiles, traceable calculation descriptions, coverage caveats, corrections/removal workflow, human review before publication. Synthetic fixture prototypes only at present; application should be updated with real implementation evidence before submission.

Open items: applicant account, API project ID, privacy policy, exact client surfaces, audit evidence, data-flow diagram, final requested metric formulas and retention schedule. Do not invent these. Consult the official quota/audit form and select Analytics & Reporting under use cases if appropriate. Do not submit without explicit owner authorization. No guarantee of approval.

## 2026-12-13 status
Synthetic living-broadcast pilots accepted by owner; 46 Python tests and x86_64 Nix CI passed. Storage/deletion controls not yet implemented. C07-A prepares offline evidence and updates this draft before any owner-reviewed submission. No project ID or credentials established.

## Updated readiness
Verified CI run 49146438024 on 85e836d: all 60 Python tests passed, including 14 acquisition tests; x86_64-linux Nix full pipeline passed. No live requests or credentials. ARM64 unverified.
See [A03 evidence pack](c07-a03-evidence.md) for current implementation status and requested metric permissions. Earlier planned-control statements are historical; live deployment controls remain outstanding. Not submitted.
