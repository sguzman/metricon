# C01 — Legacy repository inventory

Audited 2026-12-12 through connected GitHub: root directory and first 30 README lines where available. Exactly 15 selected repositories; two without README. This is a triage inventory, not a code, license, security or data provenance audit. Language labels are README/manifest/layout indicators, not language statistics. No SQL dumps, data files, env files, or credentials opened, no code executed or copied. Every repository's reuse license and historical collection/redistribution rights remain unverified; even the presence of LICENSE does not establish data rights. Public links below are evidence for this audit.

| Repository | Observed purpose/evidence | Language indication | Disposition |
|---|---|---|---|
| [mercata](https://github.com/sguzman/mercata) | Research atlas; README states 399 YouTube tasks; ontology, specimens, pipeline, tests | HTML/JSON-oriented research tree; language not verified | Reference methodology and community evidence; do not import entire atlas |
| [yt-schema](https://github.com/sguzman/yt-schema) | Python project with src, pyproject, compose and lockfiles; placeholder README | Python (manifest) | Adapt schema ideas after field-level review; no direct copy yet |
| [youtube-channel-stats](https://github.com/sguzman/youtube-channel-stats) | Channel metadata/time-series tables and weighted selection; data/schema/src | Python/Rust (README) | Reference topology; do not import data or scraper |
| [youtube-channels-stats](https://github.com/sguzman/youtube-channels-stats) | README explicitly describes scraping without official API | Python (requirements) | Quarantine collection method |
| [youtube-video-stats](https://github.com/sguzman/youtube-video-stats) | README identifies improved channel scraper; src/test.json | Python (requirements) | Quarantine collection method and sample data |
| [rusty-yt-stats-collector](https://github.com/sguzman/rusty-yt-stats-collector) | Rust web app parsing channels into PostgreSQL | Rust (Cargo.toml) | Reference database boundaries; ingestion not approved |
| [tseries-mrbeast-scrape](https://github.com/sguzman/tseries-mrbeast-scrape) | README placeholder; data.json and src present | Python (pyproject) | Quarantine data; possible historical case-study lead only |
| [youtube-new-gen](https://github.com/sguzman/youtube-new-gen) | Generalized stat collection engine; db and compose; .env.dev present, unopened | SQL/container-oriented tree; code language unknown | Reference schema topology; do not inspect env or copy database |
| [youtube-stats-grab](https://github.com/sguzman/youtube-stats-grab) | README identifies improved channel scraper; src/test.json | Python (requirements) | Quarantine collector and payload |
| [youtube-videos-dump](https://github.com/sguzman/youtube-videos-dump) | README identifies scraped video SQL list | SQL | Quarantine entire payload; not downloaded |
| [youtube-channels-dump](https://github.com/sguzman/youtube-channels-dump) | Root contains youtube_channels_channels.sql; no README | SQL | Quarantine entire payload; not downloaded |
| [django_backend2](https://github.com/sguzman/django_backend2) | Django project and django_youtube_app; no README | Python (Django layout) | Reference API separation if needed; exact functionality unverified |
| [go-gin-backend](https://github.com/sguzman/go-gin-backend) | main.go and Dockerfile; minimal README | Go | Reference API service only; no immediate need |
| [vue-frontend](https://github.com/sguzman/vue-frontend) | Vue project; README npm workflow | JavaScript/Vue | Reference interface ideas only; no npm dependency or code reuse |
| [youtubeuploader](https://github.com/sguzman/youtubeuploader) | Scripted uploads with OAuth and bandwidth limiting; README links upstream porjo/youtubeuploader | Go (go.mod) | Reference upstream/current API for gated C10; no credentials or execution |

## Integration decision
Use Mercata as a conceptual downstream research reference; use the earlier schema and time-series architecture as design leads, not dependencies. Start with one standard-library Python CLI, deterministic JSON fixtures and simple local storage only as needed. No microservices, PostgreSQL, Kubernetes, web UI or upload dependency in C02. Later evaluate source code and license before any actual reuse. All historical payloads remain quarantined pending rights and provenance; no copying of old collection approaches. The selected 15 cover the planned roles; stop discovery here rather than expanding the campaign.
