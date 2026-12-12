# C01 — Source feasibility decision (2026-12-12)

Primary official references rechecked:
- https://developers.google.com/youtube/terms/developer-policies
- https://developers.google.com/youtube/terms/developer-policies-guide
- https://developers.google.com/youtube/terms/derived-metrics-policy
- https://developers.google.com/youtube/data/determine_quota_cost
- https://developers.google.com/youtube/data/guides/quota_and_compliance_audits

## Decision matrix
| Product capability | Source route | Coverage / limitation | Decision |
|---|---|---|---|
| Current raw public counts | Official channels.list / videos.list | Selected IDs only; rounded/hidden counts, definition changes | Baseline use conditional on credentials, display/storage and audiovisual publication review |
| Discovery | Official search.list / uploads playlist | Selected query results, not population estimates | Conditional baseline; no census |
| Growth, velocity, custom rankings | API analytics amendment | Specific allowed derived metrics; audit/application approval required | Gated |
| Historical snapshots | Accepted analytics storage amendment | Certain statistics up to 36 calendar months; not indefinite; metadata rules continue | Gated |
| Forecasts and community aggregation | Explicit use-case review | No blanket permission inferred from amendment | Gated |
| Permanent published videos with real metrics | Explicit audiovisual display/retention clarification | Immutable video and archived frames complicate expiry and deletion | Gated |
| Opt-in creator stories | Direct creator-supplied rights-cleared material | Selection bias; permission and source lineage must be checked, especially if API-derived | Possible later bounded editorial route; not activated |
| Legacy dumps | Historical files, provenance unverified | Acquisition date, terms, accuracy, retention unknown | Quarantine |
| Fictional episodes | Independently generated fictional fixtures | Not evidence of real platform activity | Enabled for offline testing |

## Least-cost route
Do not buy data or request larger quota. Finish three unpublished synthetic pilots first. Existing default quotas (100 search calls, 100 insert calls, 10,000 units for other endpoints per day) are ample in principle for the proposed small watchlist; actual project quota and API rights are unverified. Request narrowly scoped analytics permission only after the owner elects to pursue live mode; approval is not assumed. A rights-cleared creator-supplied editorial pilot or baseline-only current-count story can be separately considered if the analytics route is declined, but no circumvention of API policies or permanent-archive assumption. If no suitable source is authorized, stop live work rather than pretending synthetic figures are real.

## Remaining questions for YouTube
Whether the analytics client may publish selected derived findings in public audiovisual episodes; whether watchlist aggregations and forecasts are allowed; exact data expiry, deletion and correction duties for archived video, thumbnails and transcripts; attribution/branding requirements; how to handle withdrawn/deleted source content; whether a public code repository with synthetic fixtures and no API payload is acceptable. Approval may be narrower than requested. No submission made and no keys created.
