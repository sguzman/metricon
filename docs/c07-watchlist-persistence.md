# Durable watchlist and quota-conservation contract

Owner requirement, 2026-12-13: preserve monitored channels and statistical collection state across runs and conversations; avoid repeated discovery and quota waste.

Public Git: independently curated editorial selection rules, source-rights-cleared seed references, schemas, cohort definitions, collection configuration, fictional examples and backup/recovery runbooks. Never commit API-returned identifiers, metadata, metric snapshots, credentials or derived API records by default. Private local persistent SQLite: discovered identifiers and provenance, monitored channel/video membership, upload playlist references, discovery timestamps, next refresh/expiry, last observation, collection cursor, quota counters and permitted historical metrics. Real records must remain within approved retention; no indefinite registry exemption inferred. Maintain separately sourced editorial intent where permissible so expired API records can be refreshed without broad rediscovery. Use source-specific refresh/deletion and revocation controls, including caches/backups. Do not keep expired data merely to conserve quota.

Batch by known IDs (channels.list and videos.list, up to 50 each where supported): at 60 channels and 300 videos, estimated 2+6 statistics requests per snapshot. Discovery, retries, metadata refresh and pagination additional; no guaranteed quota cost. Search only for new candidates or unresolved references, not routine refresh. Keep private durable storage outside Git; backup retention must respect data expiry. Implementation and deployment pending separate live-readiness review; current acquisition.py remains fictional-only. No scheduler or live calls authorized. This is a requirement for existing C07/C08 work, not an added campaign.

Official references checked 2026-12-13:
- https://developers.google.com/youtube/terms/derived-metrics-policy
- https://developers.google.com/youtube/terms/developer-policies/
- https://developers.google.com/youtube/data/reference/rest/v3/channels/list
